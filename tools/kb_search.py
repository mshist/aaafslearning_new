#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
kb_search.py — 混合检索 (BM25 全文 + 向量语义, RRF 融合)

用法:
  python tools/kb_search.py "原型网络 跨域"
  python tools/kb_search.py "how does ICL work" --json
  python tools/kb_search.py "后门攻击" --type paper -k 5
  python tools/kb_search.py "样本选择" --family Optimization-based
  python tools/kb_search.py "原型" --no-semantic        # 只走全文, 秒回
"""
import argparse
import re
import json
import os
import sqlite3
import sys
from pathlib import Path

os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")
os.environ.setdefault("HF_ENDPOINT", "https://hf-mirror.com")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "kb_data" / "kb.sqlite3"
MODEL_DIR = ROOT / "kb_data" / "models"
EMBED_MODEL = "BAAI/bge-small-zh-v1.5"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kb_index import tokenize_text  # noqa: E402

TYPE_LABEL = {"paper": "论文", "method": "方法", "concept": "概念",
              "domain": "领域", "note": "笔记", "source": "源文档", "inbox": "收件箱"}


def fts_query(query):
    toks = tokenize_text(query).split()
    if not toks:
        return ""
    return " OR ".join('"%s"' % t.replace('"', '""') for t in toks)


def fts_search(con, query, limit, ftype=None, family=None):
    q = fts_query(query)
    if not q:
        return []
    sql = """
      SELECT c.id, d.path, d.title, c.heading, c.text, d.dtype,
             bm25(chunks_fts, 8.0, 3.0)
             / (CASE WHEN c.nav=1 THEN 6.0 ELSE 1.0 END)
             / (CASE WHEN d.path LIKE '90 Sources/%' THEN 3.0 ELSE 1.0 END) AS s
      FROM chunks_fts
      JOIN chunks c ON c.id = chunks_fts.rowid
      JOIN docs d   ON d.id = c.doc_id
      WHERE chunks_fts MATCH ?
    """
    params = [q]
    if ftype:
        sql += " AND d.dtype = ?"
        params.append(ftype)
    if family:
        sql += " AND d.family = ?"
        params.append(family)
    sql += " ORDER BY s LIMIT ?"
    params.append(limit)
    try:
        return con.execute(sql, params).fetchall()
    except sqlite3.OperationalError as e:
        print(f"[warn] FTS 查询失败: {e}", file=sys.stderr)
        return []


_EMB = None


def get_embedder():
    global _EMB
    if _EMB is None:
        from fastembed import TextEmbedding
        _EMB = TextEmbedding(EMBED_MODEL, cache_dir=str(MODEL_DIR))
    return _EMB


def vec_search(con, query, limit, ftype=None, family=None):
    import numpy as np
    try:
        emb = get_embedder()
        qv = np.asarray(list(emb.embed([query]))[0], dtype="float32")
    except Exception as e:
        print(f"[warn] 语义检索不可用: {e}", file=sys.stderr)
        return []

    sql = """SELECT v.chunk_id, v.vec, v.dim, d.path, d.title, c.heading, c.text, d.dtype, c.nav
             FROM vectors v JOIN chunks c ON c.id = v.chunk_id
             JOIN docs d ON d.id = c.doc_id WHERE 1=1"""
    params = []
    if ftype:
        sql += " AND d.dtype = ?"
        params.append(ftype)
    if family:
        sql += " AND d.family = ?"
        params.append(family)
    rows = con.execute(sql, params).fetchall()
    if not rows:
        return []

    dim = rows[0][2]
    mat = np.frombuffer(b"".join(r[1] for r in rows), dtype="float32").reshape(len(rows), dim)
    mat = mat / (np.linalg.norm(mat, axis=1, keepdims=True) + 1e-9)
    qv = qv / (np.linalg.norm(qv) + 1e-9)
    sims = mat @ qv
    # 导航性块降权, 避免「关联」小节里堆砌的关键词盖过正文
    nav_mask = np.array([r[8] or 0 for r in rows], dtype="float32")
    sims = sims * np.where(nav_mask == 1, 0.4, 1.0)
    # 全文镜像（90 Sources/导入全文）降权, 避免"正文"压过卡片与笔记
    src_mask = np.array([1 if str(r[3]).startswith("90 Sources/") else 0 for r in rows], dtype="float32")
    sims = sims * np.where(src_mask == 1, 0.35, 1.0)
    order = np.argsort(-sims)[:limit]
    return [(rows[i][0], rows[i][3], rows[i][4], rows[i][5], rows[i][6],
             rows[i][7], float(-sims[i])) for i in order]


def rrf(rank_lists, k=60):
    score, src = {}, {}
    for name, lst in rank_lists:
        for r, row in enumerate(lst):
            cid = row[0]
            score[cid] = score.get(cid, 0.0) + 1.0 / (k + r + 1)
            src.setdefault(cid, []).append(name)
    return sorted(score.items(), key=lambda x: -x[1]), src


def clean_md(s):
    """去掉 markdown / callout / 公式标记, 只留可读文字"""
    s = re.sub(r"^>\s*\[![^\]]+\][-+]?\s*", "", s, flags=re.M)
    s = re.sub(r"^\s*#{1,6}\s*", "", s, flags=re.M)
    s = re.sub(r"^\s*>\s?", "", s, flags=re.M)
    s = re.sub(r"^\s*[-*+]\s+", "", s, flags=re.M)
    s = re.sub(r"^\s*\|.*\|\s*$", "", s, flags=re.M)
    s = re.sub(r"\*\*|__|`|\$\$?", "", s)
    s = re.sub(r"\[\[([^\]]+)\]\]", r"\1", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def snippet(text, query, width=300):
    text = clean_md(text)
    toks = [t for t in tokenize_text(query).split() if len(t) >= 2]
    pos = min([text.find(t) for t in toks if t in text], default=-1)
    if pos > 60:
        return "…" + text[pos - 40:pos - 40 + width]
    return text[:width] + ("…" if len(text) > width else "")


def search(query, k=8, ftype=None, family=None, semantic=True):
    """混合检索主入口, 返回结构化结果列表"""
    con = sqlite3.connect(DB_PATH)
    pool = max(k * 3, 12)
    fts = fts_search(con, query, pool, ftype, family)
    vec = [] if not semantic else vec_search(con, query, pool, ftype, family)

    merged, src = rrf([("全文", fts), ("语义", vec)])
    detail = {}
    for r in fts + vec:
        detail.setdefault(r[0], r)

    results = []
    for cid, sc in merged[:k]:
        r = detail[cid]
        _, path, title, heading, text, dtype = r[0], r[1], r[2], r[3], r[4], r[5]
        results.append({
            "score": round(sc, 5),
            "path": "vault/" + path,
            "rel": path,
            "wiki": f"[[{Path(path).stem}]]",
            "title": title,
            "heading": clean_md(heading),
            "type": dtype,
            "matched_by": src.get(cid, []),
            "snippet": snippet(text, query),
            "tokens": [t for t in tokenize_text(query).split() if len(t) >= 2][:8],
        })
    con.close()
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query", help="检索词或自然语言问题")
    ap.add_argument("-k", type=int, default=8, help="返回条数 (默认 8)")
    ap.add_argument("--type", dest="ftype", help="过滤文档类型: paper/method/concept/domain/note/source")
    ap.add_argument("--family", help="过滤技术路线: Metric-based / Optimization-based / Model-based / Generation-based")
    ap.add_argument("--json", action="store_true", help="输出 JSON (供程序/LLM 消费)")
    ap.add_argument("--no-semantic", action="store_true", help="只做全文检索, 不加载模型")
    args = ap.parse_args()

    results = search(args.query, args.k, args.ftype, args.family, not args.no_semantic)

    if args.json:
        print(json.dumps({"query": args.query, "count": len(results), "results": results},
                         ensure_ascii=False, indent=2))
        return

    if not results:
        print(f"没有找到与「{args.query}」相关的内容。")
        return

    routes = "全文" if args.no_semantic else "全文 + 语义"
    print(f"\n检索「{args.query}」  [{routes}]  命中 {len(results)} 条\n" + "─" * 72)
    for i, r in enumerate(results, 1):
        tag = TYPE_LABEL.get(r["type"], r["type"])
        print(f"{i}. [{tag}] {r['title']}")
        print(f"   {r['path']}  § {r['heading'][:40]}")
        print(f"   {r['snippet']}")
        print(f"   {'/'.join(r['matched_by'])} · {r['score']:.4f}")
        print()


if __name__ == "__main__":
    main()
