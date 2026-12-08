#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
kb_index.py — 把 vault 的 Markdown 索引进 SQLite

索引结构:
  docs     — 每个 md 文件一行 (路径 / 标题 / 类型 / hash)
  chunks   — 按标题切分的语义块
  chunks_fts — FTS5 trigram 全文索引 (rowid 对齐 chunks.id)
  vectors  — 每个 chunk 的 embedding (float32 BLOB)

用法:
  python tools/kb_index.py              # 增量更新
  python tools/kb_index.py --rebuild    # 全量重建
  python tools/kb_index.py --no-vector  # 只建全文索引 (不加载模型)
"""
import argparse
import hashlib
import json
import os
import re
import sqlite3
import sys
import time
from pathlib import Path

os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")
os.environ.setdefault("HF_ENDPOINT", "https://hf-mirror.com")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")

ROOT = Path(__file__).resolve().parent.parent
VAULT = ROOT / "vault"
DB_PATH = ROOT / "kb_data" / "kb.sqlite3"
MODEL_DIR = ROOT / "kb_data" / "models"
EMBED_MODEL = "BAAI/bge-small-zh-v1.5"

SKIP_DIRS = {".obsidian", "_templates", "_attachments", ".trash"}
MAX_CHUNK = 700          # 单块最大字符数
MIN_CHUNK = 12           # 低于此长度的块丢弃

# 导航性小节: 只罗列链接/元数据, 关键词密度高但信息量低, 检索时需降权
NAV_HEADS = {"关联", "溯源", "元信息", "我的笔记", "待补充", "怎么用这个库",
             "概念索引", "按技术路线进入", "按应用领域", "全部论文"}
NAV_PREFIX = ("相关论文", "本路线论文", "该领域的小样本论文")

# 中文停用词: 只过滤纯功能性的, 保留有检索价值的实词
STOP = set("的 了 在 是 和 与 及 或 也 都 就 而 被 把 对 从 到 中 上 下 这 那 有 为 以 其 之 于 等 个 我们 他们 可以 通过 一个 一种 以及 并且 但是 因为 所以 如果 这个 那个 进行 得到 使用 基于 怎么 如何 什么 哪些 为什么 是否 应该 能够 关于 对于 目前 现在 主要 这种 那种 一些 情况 问题 效果".split())

try:
    import jieba
    jieba.setLogLevel(60)
    for _w in (
        "小样本学习", "小样本", "零样本", "原型网络", "语义原型", "原型增强", "元学习",
        "上下文学习", "参数高效微调", "生成式数据增强", "测试时适应", "测试时提示调优",
        "分布外泛化", "组合泛化", "联邦学习", "双曲空间", "流匹配", "干净标签", "后门攻击",
        "提示调优", "提示学习", "主动学习", "样本选择", "持续学习", "灾难性遗忘",
        "扩散模型", "视觉语言模型", "多模态大模型", "图神经网络", "对比学习", "贝叶斯推断",
        "泛化理论", "跨模态对齐", "神经力场", "神经常微分方程", "赫布学习", "骨架动作识别",
        "点云表征", "移动机器人", "自动驾驶", "医疗健康", "隐私保护", "半监督学习",
        "特征对齐", "预训练模型", "基础模型", "度量学习", "微调", "冻结特征", "支持集",
        "查询集", "流形细化", "注意力机制", "轨迹预测", "动作识别",
    ):
        jieba.add_word(_w)
    _HAS_JIEBA = True
except Exception:
    _HAS_JIEBA = False


def tokenize_text(s):
    """把文本切成检索词并用空格连接, 供 FTS5 unicode61 索引和查询使用"""
    if not s:
        return ""
    if _HAS_JIEBA:
        toks = jieba.lcut(s)
    else:
        toks = re.split(r"[\s,;:()\[\]{}<>\"'`|/\\!?。，；：（）【】《》]+", s)
    out = []
    for t in toks:
        t = t.strip().lower()
        if not t or t in STOP:
            continue
        # 去掉首尾非字母数字中文的杂符 (保留 - . + 以支持 few-shot / 5-way / bge-zh)
        t = re.sub(r"^[^\w\u4e00-\u9fff]+", "", t)
        t = re.sub(r"[^\w\u4e00-\u9fff.+-]+$", "", t)
        if len(t) < 2 and not t.isdigit():
            continue
        out.append(t)
    return " ".join(out)



# ---------------------------- 解析 ----------------------------

def split_frontmatter(text):
    """返回 (frontmatter_dict, body)"""
    if not text.startswith("---"):
        return {}, text
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", text, re.S)
    if not m:
        return {}, text
    raw = m.group(1)
    body = text[m.end():]
    fm = {}
    for line in raw.splitlines():
        mm = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not mm:
            continue
        k, v = mm.group(1), mm.group(2).strip()
        if v.startswith("[") and v.endswith("]"):
            v = [x.strip().strip('"').strip("'") for x in v[1:-1].split(",") if x.strip()]
        else:
            v = v.strip('"').strip("'")
        fm[k] = v
    return fm, body


def split_chunks(body, title):
    """按标题层级把正文切成块, 超长块再按段落拆"""
    chunks = []
    cur_head = title
    buf = []

    def flush():
        nonlocal buf
        txt = "\n".join(buf).strip()
        if len(txt) >= MIN_CHUNK:
            if len(txt) <= MAX_CHUNK:
                chunks.append((cur_head, txt))
            else:
                # 按段落累积切分
                paras = [p.strip() for p in re.split(r"\n\s*\n", txt) if p.strip()]
                acc = ""
                for p in paras:
                    if len(acc) + len(p) + 2 > MAX_CHUNK and acc:
                        chunks.append((cur_head, acc.strip()))
                        acc = p
                    else:
                        acc = (acc + "\n\n" + p).strip() if acc else p
                if acc.strip():
                    chunks.append((cur_head, acc.strip()))
        buf = []

    for line in body.splitlines():
        if re.match(r"^#{1,6}\s+", line):
            flush()
            cur_head = line.lstrip("#").strip()
            buf.append(line)
        else:
            buf.append(line)
    flush()
    return chunks


def guess_type(path: Path, fm: dict):
    if fm.get("type"):
        return str(fm["type"])
    parts = path.parts
    mapping = {"10 Papers": "paper", "20 Methods": "method", "30 Concepts": "concept",
               "40 Domains": "domain", "50 Notes": "note", "90 Sources": "source",
               "00 Inbox": "inbox"}
    for p in parts:
        if p in mapping:
            return mapping[p]
    return "note"


def scan_vault():
    files = []
    for p in VAULT.rglob("*.md"):
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        files.append(p)
    return sorted(files)


def md5(s):
    return hashlib.md5(s.encode("utf-8")).hexdigest()


# ---------------------------- 数据库 ----------------------------

SCHEMA = """
PRAGMA journal_mode=WAL;
CREATE TABLE IF NOT EXISTS docs(
  id INTEGER PRIMARY KEY,
  path TEXT UNIQUE NOT NULL,
  title TEXT,
  dtype TEXT,
  family TEXT,
  mtime REAL,
  hash TEXT
);
CREATE TABLE IF NOT EXISTS chunks(
  id INTEGER PRIMARY KEY,
  doc_id INTEGER NOT NULL,
  ord INTEGER,
  heading TEXT,
  text TEXT,
  dtype TEXT,
  nav INTEGER DEFAULT 0
);
CREATE INDEX IF NOT EXISTS idx_chunks_doc ON chunks(doc_id);
CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(
  text, heading, tokenize='unicode61'
);
CREATE TABLE IF NOT EXISTS vectors(
  chunk_id INTEGER PRIMARY KEY,
  dim INTEGER,
  vec BLOB
);
CREATE TABLE IF NOT EXISTS meta(k TEXT PRIMARY KEY, v TEXT);
"""


def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    # 分词方案变更时自动重建 (旧库用的是 trigram)
    row = con.execute("SELECT sql FROM sqlite_master WHERE name='chunks_fts'").fetchone()
    if row and "unicode61" not in row[0]:
        for t in ("chunks_fts", "chunks", "vectors", "docs"):
            con.execute(f"DROP TABLE IF EXISTS {t}")
        con.commit()
        print("[info] 检测到旧索引格式, 已重建表结构")
    con.executescript(SCHEMA)
    cols = [r[1] for r in con.execute("PRAGMA table_info(docs)")]
    if "family" not in cols:
        con.execute("ALTER TABLE docs ADD COLUMN family TEXT")
        con.commit()
    ccols = [r[1] for r in con.execute("PRAGMA table_info(chunks)")]
    if "nav" not in ccols:
        for t in ("chunks_fts", "chunks", "vectors", "docs"):
            con.execute(f"DROP TABLE IF EXISTS {t}")
        con.commit()
        con.executescript(SCHEMA)
        print("[info] chunks 表结构升级, 索引已清空待重建")
    return con


# ---------------------------- 主流程 ----------------------------

def get_embedder():
    try:
        from fastembed import TextEmbedding
        return TextEmbedding(EMBED_MODEL, cache_dir=str(MODEL_DIR))
    except Exception as e:
        print(f"[warn] embedding 不可用, 降级为纯全文检索: {e}", file=sys.stderr)
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rebuild", action="store_true", help="清空后全量重建")
    ap.add_argument("--no-vector", action="store_true", help="不建向量索引")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    t0 = time.time()
    con = connect()
    if args.rebuild:
        for t in ("docs", "chunks", "vectors"):
            con.execute(f"DELETE FROM {t}")
        con.execute("DELETE FROM chunks_fts")
        con.commit()

    old = {r[0]: (r[1], r[2]) for r in con.execute("SELECT path, hash, id FROM docs")}
    files = scan_vault()

    changed, added, removed = [], [], []
    seen = set()

    for p in files:
        rel = str(p.relative_to(VAULT)).replace("\\", "/")
        seen.add(rel)
        try:
            text = p.read_text(encoding="utf-8", errors="replace")
        except Exception as e:
            print(f"[skip] {rel}: {e}", file=sys.stderr)
            continue
        h = md5(text)
        if rel in old and old[rel][0] == h:
            continue
        (changed if rel in old else added).append((rel, p, text, h))

    removed = [k for k in old if k not in seen]

    # 删除
    for rel in removed:
        did = old[rel][1]
        ids = [r[0] for r in con.execute("SELECT id FROM chunks WHERE doc_id=?", (did,))]
        for cid in ids:
            con.execute("DELETE FROM chunks_fts WHERE rowid=?", (cid,))
        con.execute("DELETE FROM vectors WHERE chunk_id IN (SELECT id FROM chunks WHERE doc_id=?)", (did,))
        con.execute("DELETE FROM chunks WHERE doc_id=?", (did,))
        con.execute("DELETE FROM docs WHERE id=?", (did,))
    for rel, p, text, h in changed:
        did = old[rel][1]
        ids = [r[0] for r in con.execute("SELECT id FROM chunks WHERE doc_id=?", (did,))]
        for cid in ids:
            con.execute("DELETE FROM chunks_fts WHERE rowid=?", (cid,))
        con.execute("DELETE FROM vectors WHERE chunk_id IN (SELECT id FROM chunks WHERE doc_id=?)", (did,))
        con.execute("DELETE FROM chunks WHERE doc_id=?", (did,))

    todo = added + changed
    pending = []   # (chunk_id, embed_text)

    for rel, p, text, h in todo:
        fm, body = split_frontmatter(text)
        title = fm.get("title") or (re.search(r"^#\s+(.+)$", body, re.M).group(1)
                                    if re.search(r"^#\s+(.+)$", body, re.M) else p.stem)
        dtype = guess_type(p, fm)
        family = str(fm.get("method_family", "") or "")

        if rel in old:
            con.execute("UPDATE docs SET title=?, dtype=?, family=?, mtime=?, hash=? WHERE path=?",
                        (title, dtype, family, p.stat().st_mtime, h, rel))
            did = old[rel][1]
        else:
            cur = con.execute("INSERT INTO docs(path,title,dtype,family,mtime,hash) VALUES(?,?,?,?,?,?)",
                              (rel, title, dtype, family, p.stat().st_mtime, h))
            did = cur.lastrowid

        for ord_, (head, chunk) in enumerate(split_chunks(body, title)):
            nav = 1 if (head in NAV_HEADS or head.startswith(NAV_PREFIX)) else 0
            cur = con.execute(
                "INSERT INTO chunks(doc_id,ord,heading,text,dtype,nav) VALUES(?,?,?,?,?,?)",
                (did, ord_, head, chunk, dtype, nav))
            cid = cur.lastrowid
            con.execute("INSERT INTO chunks_fts(rowid,text,heading) VALUES(?,?,?)",
                        (cid, tokenize_text(chunk), tokenize_text(head)))
            pending.append((cid, f"{title} / {head}\n{chunk}", (title, head, chunk, dtype)))

    con.execute("INSERT OR REPLACE INTO meta(k,v) VALUES(?,?)", ("embed_model", EMBED_MODEL))
    con.commit()

    # 向量
    n_vec = 0
    if pending and not args.no_vector:
        emb = get_embedder()
        if emb is not None:
            import numpy as np
            texts = [t for _, t, _ in pending]
            B = 32
            vecs = []
            for i in range(0, len(texts), B):
                vecs.extend(list(emb.embed(texts[i:i + B])))
            for (cid, _, _), v in zip(pending, vecs):
                a = np.asarray(v, dtype="float32")
                con.execute("INSERT OR REPLACE INTO vectors(chunk_id,dim,vec) VALUES(?,?,?)",
                            (cid, len(a), a.tobytes()))
                n_vec += 1
            con.commit()
    elif pending:
        print("[info] 跳过向量索引 (--no-vector)")

    # 统计
    nd = con.execute("SELECT COUNT(*) FROM docs").fetchone()[0]
    nc = con.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
    nv = con.execute("SELECT COUNT(*) FROM vectors").fetchone()[0]
    con.close()

    if not args.quiet:
        print(f"新增 {len(added)} / 更新 {len(changed)} / 删除 {len(removed)} 文档")
        print(f"向量化 {n_vec} 块 | 库内: {nd} 文档, {nc} 块, {nv} 向量 | 耗时 {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
