#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
inbox_import.py — 收件箱增量导入

把新论文丢进 收件箱/ 目录，运行本脚本即自动入库：
  1) 扫描 收件箱/ 下的 pdf/caj/docx/doc/pptx/md/txt/epub/xlsx/ipynb
  2) 按文件内容 md5 与库内已归档原件比对，重复的跳过
  3) 抽文本 → 建卡片（编号接着现有卡片往下排）→ 归档原件 → 写全文 Markdown
  4) 追加到 收件箱导入记录，最后更新 SQLite 检索索引
  5) 成功的原件移到 收件箱/_已导入/<批次>/，失败的留在原处

用法:
  python tools/inbox_import.py             # 导入 + 更新索引
  python tools/inbox_import.py --dry       # 只预演，不动任何文件
  python tools/inbox_import.py --keep      # 导入后不移动原件
  python tools/inbox_import.py --no-index  # 导入但先不重建索引（快）
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ingest_batch as ib  # noqa: E402  复用抽取与标题/分类/路线判定

VAULT = ROOT / "vault"
DATA = ROOT / "kb_data"
INBOX = ROOT / "收件箱"
DONE = INBOX / "_已导入"
ATT_DIR = VAULT / "_attachments" / "收件箱"
CARD_DIR = VAULT / "11 Imported Papers"
MISC_DIR = VAULT / "90 Sources" / "导入杂项"
FULL_DIR = VAULT / "90 Sources" / "导入全文"
LOG_JSON = DATA / "inbox_log.json"
LOG_MD = VAULT / "90 Sources" / "收件箱导入记录.md"
HASH_CACHE = DATA / "attachment_hashes.json"

FAM_LINK = {
    "Metric-based": "Metric-based 度量学习",
    "Optimization-based": "Optimization-based 优化基础",
    "Model-based": "Model-based 模型与上下文",
    "Generation-based": "Generation-based 生成式增强",
}

# 补两个英文核心词：原型网络/度量学习系论文英文里最常出现的就是 prototype(s)
for _kw in ("prototype", "prototypes", "support set", "query set"):
    if _kw not in ib.FAMILY_KW["Metric-based"]:
        ib.FAMILY_KW["Metric-based"].append(_kw)


def smart_slug(title: str, n: int = 44) -> str:
    """按词边界截断，别把英文单词切成半个，也别留个介词在末尾"""
    s = ib.slug(title, n)
    if len(s) >= n and " " in s:
        s = s.rsplit(" ", 1)[0]
    while True:
        m = re.search(r"\s+(for|of|with|and|in|on|to|the|a|an|via|by|from|under|using|toward|towards)$",
                      s, re.I)
        if not m:
            break
        s = s[:m.start()]
    return s.strip(" .-")

README_TXT = """这个文件夹是知识库的「收件箱」。

怎么用：
  1. 把新下载的论文（PDF / CAJ / DOCX / PPTX / MD 都行）直接丢进这里，可以建子文件夹分类。
  2. 双击项目根目录的「导入新论文.bat」，或者在这个窗口里运行：
         python tools/inbox_import.py
  3. 导入完成后，原件会自动移到本文件夹下的 _已导入\\<批次>\\ 里，
     同时在 vault\\11 Imported Papers\\ 生成卡片、在 vault\\_attachments\\收件箱\\ 存一份镜像。
  4. 导入过程会顺带更新检索索引，完成后直接在网页里搜就能搜到。

重复的文件会按内容自动跳过，不会重复建卡。
"""


# ---------------------------- 工具 ----------------------------

def log(msg=""):
    print(msg, flush=True)


def now_batch():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def inbox_files():
    if not INBOX.exists():
        return []
    out = []
    for p in sorted(INBOX.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(INBOX)
        if rel.parts[0].startswith("_") or p.name.startswith("."):
            continue
        if p.suffix.lower() not in ib.DOC_EXT:
            continue
        out.append(p)
    return out


def existing_index():
    """库内 _attachments 里所有原件的 (size -> {md5})，带 mtime 缓存避免每次全量算哈希"""
    cache = {}
    if HASH_CACHE.exists():
        try:
            cache = json.loads(HASH_CACHE.read_text(encoding="utf-8"))
        except Exception:
            cache = {}
    idx, fresh = {}, {}
    for p in (VAULT / "_attachments").rglob("*"):
        if not p.is_file():
            continue
        try:
            st = p.stat()
        except OSError:
            continue
        rel = str(p.relative_to(VAULT)).replace("\\", "/")
        stamp = f"{st.st_size}:{int(st.st_mtime)}"
        old = cache.get(rel)
        h = old[1] if (old and old[0] == stamp) else ib.md5(p)
        fresh[rel] = [stamp, h]
        idx.setdefault(st.st_size, set()).add(h)
    try:
        HASH_CACHE.write_text(json.dumps(fresh, ensure_ascii=False), encoding="utf-8")
    except OSError:
        pass
    return idx


def next_no():
    nums = [0]
    for d in (CARD_DIR, MISC_DIR):
        if not d.exists():
            continue
        for p in d.glob("*.md"):
            m = re.match(r"^(\d{3,}) ", p.name)
            if m:
                nums.append(int(m.group(1)))
    return max(nums) + 1


def load_log():
    if LOG_JSON.exists():
        try:
            return json.loads(LOG_JSON.read_text(encoding="utf-8"))
        except Exception:
            return []
    return []


def uniq_base(base, out_dir):
    cand, n = base, 1
    while (out_dir / f"{cand}.md").exists() or (FULL_DIR / f"{cand}.md").exists():
        cand = f"{base}·{n}"
        n += 1
    return cand


# ---------------------------- 建卡 ----------------------------

def build_record(path: Path) -> dict:
    """抽文本 + 判定元信息，返回一条入库记录"""
    ext = path.suffix.lower()
    try:
        text, meta = ib.extract_one(path)
        err = ""
    except Exception as e:  # 损坏件/加密件
        text, meta, err = "", {}, f"{type(e).__name__}: {e}"

    row = {"path": str(path), "rel": str(path.relative_to(INBOX)).replace("\\", "/"),
           "ext": ext, "size": path.stat().st_size}
    title = ib.pick_title(row, text, meta).strip().strip("*").strip("_").strip()
    if not title:
        title = path.stem
    abstract, keywords = ib.grab_abstract(text)

    arxiv = ""
    m = re.search(r"arXiv:\s*(\d{4}\.\d{4,5})(v\d+)?", text) or \
        re.search(r"\b(\d{4}\.\d{4,5})(v\d+)?\b", path.name)
    if m:
        arxiv = m.group(1)

    year = ib.pick_year(text, meta, arxiv)
    family = ib.pick_family(text, title)
    if re.search(r"问题重述|模型假设|符号说明|灵敏度分析|数学建模竞赛|问题一的|问题二", text[:25000]):
        family = ""
    domains = ib.pick_domains(text, title)
    cat, kind_label = ib.classify_doc(row, text)

    is_cn_thesis = bool(re.search(r"学位论文|指导教师|培养单位|学科专业", text[:6000]))
    if arxiv:
        venue, status = f"arXiv 预印本 (arXiv:{arxiv})", "preprint"
    elif is_cn_thesis:
        venue, status = "CNKI 学位论文", "thesis"
    elif ext == ".caj":
        venue, status = "CNKI 文献（CAJ 原件，未抽文本）", "unknown"
    elif ext == ".docx":
        venue, status = "本地文档（自撰/翻译稿）", "draft"
    elif ext == ".pptx":
        venue, status = "本地 PPT", "draft"
    elif re.search(r"中文|期刊|学报|Vol\.|第\s*\d+\s*卷", text[:3000]):
        venue, status = "中文期刊/会议", "published"
    else:
        venue, status = "本地文献", "unknown"

    kf = ""
    if abstract:
        sents = re.split(r"(?<=[。.!?])\s*", abstract)
        full = ib.one_line(" ".join(sents[:2]), 400)
        if len(full) > 150:
            cut = max(full.rfind("。"), full.rfind(". "))
            kf = full[:cut + 1] if cut > 40 else full[:150].rstrip() + "…"
        else:
            kf = full
    if not kf:
        kf = "（未抽到摘要，见原件）" if not err else f"（原件解析失败：{err}）"

    return {"title": title, "abstract": abstract, "keywords": keywords, "year": year,
            "arxiv": arxiv, "family": family, "domains": domains, "cat": cat,
            "kind": kind_label, "venue": venue, "status": status, "kf": kf,
            "text": text, "text_chars": len(text), "meta": meta, "error": err,
            "authors": ib.pick_authors(row, title, text, meta), "rel": row["rel"]}


def write_card(no: int, rec: dict, path: Path, batch: str, today: str) -> tuple[str, str]:
    """写卡片 + 全文，返回 (卡片文件名, 附件相对路径)"""
    title = rec["title"]
    base = uniq_base(f"{no:03d} {smart_slug(title) or 'untitled'}", CARD_DIR)
    out_dir = CARD_DIR if rec["cat"] == "paper" else MISC_DIR
    out_dir.mkdir(parents=True, exist_ok=True)
    FULL_DIR.mkdir(parents=True, exist_ok=True)

    # 原件归档
    att_dst = ATT_DIR / rec["rel"]
    att_dst.parent.mkdir(parents=True, exist_ok=True)
    if not att_dst.exists():
        shutil.copy2(path, att_dst)
    att_link = str(att_dst.relative_to(VAULT)).replace("\\", "/")

    # 全文 Markdown
    text = rec["text"]
    head = (f"---\ntype: source\ntitle: \"全文：{ib.fm_escape(title)}\"\n"
            f"paper: \"[[{base}]]\"\nsource_file: \"{rec['rel']}\"\nchars: {len(text)}\n"
            f"created: {today}\n---\n\n# 全文：{title}\n\n"
            f"> [!warning] 自动抽取\n> 由收件箱导入自动抽取，未校对；公式、表格、图注可能丢失或错位。"
            f"原件：`收件箱/{rec['rel']}`\n\n")
    body = text if text.strip() else "（该格式无法抽取文本，仅保留原件，见附件）\n"
    if not text.lstrip().startswith("## ["):
        body = "## 正文\n\n" + body
    (FULL_DIR / f"{base}.md").write_text(head + body, encoding="utf-8")

    au = ", ".join(f'"{ib.fm_escape(a)}"' for a in rec["authors"])
    fam = rec["family"]
    fam_link = f"[[{FAM_LINK[fam]}]]" if fam else "—（待归类）"
    dom_cell = "、".join(f"[[{d}]]" for d in rec["domains"]) if rec["domains"] else "—"

    if rec["cat"] == "paper":
        card = f"""---
type: paper
title: "{ib.fm_escape(title)}"
short: ""
authors: [{au}]
year: {rec['year'] if rec['year'] else ''}
venue: "{ib.fm_escape(rec['venue'])}"
arxiv: "{rec['arxiv']}"
doi: ""
status: {rec['status']}
method_family: "{fam}"
application: [{', '.join(f'"{d}"' for d in rec['domains'])}]
tags: [paper, import, inbox]
key_finding: "{ib.fm_escape(rec['kf'])}"
source_file: "收件箱/{rec['rel']}"
import_batch: "{batch}"
text_chars: {rec['text_chars']}
created: {today}
---

# {title}

> [!abstract] 一句话结论
> {rec['kf']}
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | {", ".join(rec['authors']) or "—"} |
| 出处 | {rec['venue']}{(" / " + str(rec['year'])) if rec['year'] else ""} |
| 技术路线 | {fam_link} |
| 应用领域 | {dom_cell} |
| 原件 | [[{att_link}\\|打开原件]] |
| 全文 | [[{base}]] |
| 来源 | 收件箱/{rec['rel']} |

## 方法要点

> 自动入库，未做人工提炼。读后在此补 3–5 条。

## 摘要（原文）

{rec['abstract'] or "（未抽到摘要段，可能是扫描件或版式特殊，请直接看原件）"}

## 关键词（原文）

{rec['keywords'] or "—"}

## 我的笔记

## 关联

- 技术路线：{fam_link}
- 应用领域：{dom_cell}
- 导入批次：[[收件箱导入记录]]

## 溯源

- 原路径：`收件箱/{rec['rel']}`
- 归档：`{att_link}`
- 全文抽取：[[{base}]]（{rec['text_chars']} 字）
"""
    else:
        card = f"""---
type: source
title: "{ib.fm_escape(title)}"
kind: "{rec['kind']}"
source_file: "收件箱/{rec['rel']}"
import_batch: "{batch}"
text_chars: {rec['text_chars']}
created: {today}
---

# {title}

> [!info] 说明
> 该文件不是研究论文（类型：**{rec['kind']}**），只归档原件 + 抽取文本，供检索与溯源。

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 类型 | {rec['kind']} |
| 原件 | [[{att_link}\\|打开原件]] |
| 全文 | [[{base}]] |
| 来源 | 收件箱/{rec['rel']} |

## 摘要（原文）

{rec['abstract'] or "—"}

## 我的笔记

## 关联

- 导入批次：[[收件箱导入记录]]

## 溯源

- 原路径：`收件箱/{rec['rel']}`
- 归档：`{att_link}`
- 全文抽取：[[{base}]]（{rec['text_chars']} 字）
"""
    (out_dir / f"{base}.md").write_text(card, encoding="utf-8")
    return base, att_link


# ---------------------------- 记录页 ----------------------------

def write_log_md(batches: list):
    lines = ["---", "type: index", 'title: "收件箱导入记录"', "tags: [index, import]",
             f"created: {datetime.now().strftime('%Y-%m-%d')}", "---", "",
             "# 收件箱导入记录", "",
             "> 每次把文件丢进 `收件箱/` 再运行导入，这里就会追加一条。"
             "原件镜像在 `vault/_attachments/收件箱/`，卡片在 `11 Imported Papers/`（论文）"
             "或 `90 Sources/导入杂项/`（参考资料）。", ""]
    if not batches:
        lines.append("（还没有导入过任何文件）")
    for b in reversed(batches):
        n_p = sum(1 for i in b["items"] if i.get("cat") == "paper")
        lines.append(f"## {b['batch']} · {len(b['items'])} 个文件"
                     f"（论文 {n_p} / 参考 {len(b['items']) - n_p}）")
        lines.append("")
        if b["items"]:
            lines.append("| # | 条目 | 年 | 路线 | 类型 | 抽文 |")
            lines.append("| :-- | :--- | :-- | :--- | :--- | :-- |")
            for i in b["items"]:
                fam = i["family"].split("-")[0] if i.get("family") else "—"
                lines.append(f"| {i['no']} | [[{i['card']}]] | {i.get('year') or '—'} | "
                             f"{fam} | {i.get('kind') or '—'} | {i.get('text_chars') or '—'} |")
        else:
            lines.append("（本批没有新增条目）")
        if b.get("skipped"):
            lines.append("")
            lines.append("**跳过（内容与库内已有文件相同）**：")
            for s in b["skipped"]:
                lines.append(f"- `{s}`")
        if b.get("failed"):
            lines.append("")
            lines.append("**未处理（无法读取，原件留在收件箱）**：")
            for s in b["failed"]:
                lines.append(f"- `{s}`")
        lines.append("")
    LOG_MD.parent.mkdir(parents=True, exist_ok=True)
    LOG_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------------------------- 主流程 ----------------------------

def run_index():
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "kb_index.py")],
                       capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env=env, cwd=str(ROOT))
    tail = [x for x in (r.stdout or "").strip().splitlines() if x.strip()][-3:]
    for x in tail:
        log("  " + x)
    if r.returncode != 0 and r.stderr:
        log("  [索引报错] " + r.stderr.strip().splitlines()[-1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true", help="只预演，不写任何文件")
    ap.add_argument("--keep", action="store_true", help="导入后不移动原件")
    ap.add_argument("--no-index", action="store_true", help="不重建索引")
    ap.add_argument("--wait", action="store_true", help="收件箱为空时等用户放文件再继续")
    a = ap.parse_args()

    INBOX.mkdir(exist_ok=True)
    DONE.mkdir(exist_ok=True)
    note = INBOX / "_放这里.txt"
    if not note.exists():
        note.write_text(README_TXT, encoding="utf-8-sig")

    files = inbox_files()
    if not files and a.wait:
        log("收件箱现在是空的。")
        log(f"把这个窗口放着，去把论文复制到：  {INBOX}")
        log("放好后回到这里按回车，我就开始导入（直接关窗口 = 取消）。")
        try:
            input()
        except (EOFError, KeyboardInterrupt):
            return 0
        files = inbox_files()
    if not files:
        log("收件箱是空的。")
        log(f"把 PDF 等文件放进：  {INBOX}")
        log("然后再运行一次即可。")
        return 0

    log(f"收件箱里有 {len(files)} 个文件，开始检查 ...")
    idx = existing_index()
    seen_md5, items, skipped, failed = set(), [], [], []
    batch = now_batch()
    today = datetime.now().strftime("%Y-%m-%d")
    no = next_no()

    for p in files:
        rel = str(p.relative_to(INBOX)).replace("\\", "/")
        try:
            h = ib.md5(p)
            size = p.stat().st_size
        except OSError as e:
            failed.append(f"{rel}（读取失败：{e}）")
            log(f"  [失败] {rel}：读取失败")
            continue
        if h in idx.get(size, set()):
            skipped.append(f"{rel}（库内已有相同内容）")
            log(f"  [跳过] {rel}：库里已经有同一份文件")
            continue
        if h in seen_md5:
            skipped.append(f"{rel}（本批内重复）")
            log(f"  [跳过] {rel}：本次收件箱里有重复副本")
            continue
        seen_md5.add(h)

        rec = build_record(p)
        if a.dry:
            log(f"  [预演] {rel} → {no:03d} {rec['title'][:44]}"
                f"（{rec['cat']} / {rec['text_chars']} 字）")
            items.append({"no": no, "card": f"（预演）{no:03d} {smart_slug(rec['title'])}",
                          "title": rec["title"], "cat": rec["cat"], "kind": rec["kind"],
                          "family": rec["family"], "year": rec["year"],
                          "text_chars": rec["text_chars"]})
            no += 1
            continue

        base, att = write_card(no, rec, p, batch, today)
        flag = "" if rec["text_chars"] >= 300 else "（文本很少，已按原件归档）"
        log(f"  [新增] {rel} → {base}{flag}")
        items.append({"no": no, "card": base, "title": rec["title"], "cat": rec["cat"],
                      "kind": rec["kind"], "family": rec["family"], "year": rec["year"],
                      "text_chars": rec["text_chars"], "attachment": att,
                      "error": rec["error"]})
        no += 1

    if a.dry:
        log("")
        log(f"预演结束：会新增 {len(items)} 个条目，跳过 {len(skipped)} 个。"
            f"（--dry 模式没有改动任何文件）")
        return 0

    # 记录
    batches = load_log()
    if items or skipped or failed:
        batches.append({"batch": batch, "items": items, "skipped": skipped,
                        "failed": failed})
        LOG_JSON.parent.mkdir(exist_ok=True)
        LOG_JSON.write_text(json.dumps(batches, ensure_ascii=False, indent=2), encoding="utf-8")
    write_log_md(batches)

    # 移动原件
    if not a.keep and (items or skipped):
        sub = batch.replace(":", "").replace(" ", "_")
        moved = 0
        for p in files:
            rel = p.relative_to(INBOX)
            if str(rel).replace("\\", "/") in [f.split("（")[0] for f in failed]:
                continue
            dst = DONE / sub / rel
            try:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(p), str(dst))
                moved += 1
            except OSError as e:
                log(f"  [警告] 移动 {rel} 失败：{e}（原件仍在收件箱）")
        if moved:
            log(f"原件已移到： 收件箱/_已导入/{sub}/（{moved} 个）")

    log("")
    n_p = sum(1 for i in items if i.get("cat") == "paper")
    log(f"本次入库 {len(items)} 个（论文 {n_p} / 参考 {len(items) - n_p}），"
        f"跳过重复 {len(skipped)} 个，未处理 {len(failed)} 个")
    if items:
        log(f"索引记录页：  {LOG_MD.relative_to(ROOT)}")

    if not a.no_index and items:
        log("")
        log("更新检索索引 ...")
        run_index()
    elif items:
        log("（--no-index：索引未更新，稍后可双击「更新索引.bat」）")

    return 2 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
