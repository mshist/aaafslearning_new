# -*- coding: utf-8 -*-
"""把 aaafslearning_new 的论文笔记生成 NoteExpress 可导入的 RIS。
只读笔记，不改动任何原文件。
"""
import json
import re
from pathlib import Path

import yaml

VAULT = Path(r"D:\aaafslearning_new\vault")
OUT_DIR = Path(r"D:\aaafslearning_new\_noteexpress")
SRC_DIRS = ["10 Papers", "11 Imported Papers"]
ATTACH_ROOT = VAULT / "_attachments"

CONF_KW = ("conference", "proceedings", "cvpr", "iccv", "eccv", "neurips", "nips",
           "icml", "iclr", "aaai", "ijcai", "acl", "emnlp", "会议", "workshop")


def split_frontmatter(text: str):
    t = text.lstrip("\ufeff")
    if not t.startswith("---"):
        return {}, t
    parts = t.split("---", 2)
    if len(parts) < 3:
        return {}, t
    try:
        fm = yaml.safe_load(parts[1]) or {}
    except Exception:
        fm = {}
    return (fm if isinstance(fm, dict) else {}), parts[2]


def first_heading(body: str):
    m = re.search(r"^#\s+(.+)$", body, re.M)
    return m.group(1).strip() if m else None


def resolve_attachment(body: str, arxiv: str):
    """优先用笔记里的 [[_attachments/...]] 链接，其次按 arxiv 号在附件库里找。"""
    for m in re.finditer(r"\[\[(_attachments/[^\]|]+)", body):
        rel = m.group(1).strip().rstrip("\\").strip()   # 表格里的 \| 会留下尾部反斜杠
        p = VAULT / rel
        if p.exists() and p.is_file():
            return p
    base = next(iter(ATTACH_ROOT.glob("*")), None)
    if base and arxiv:
        hit = list(base.rglob(f"*{arxiv}*.pdf"))
        if hit:
            return hit[0]
    return None


def as_list(v):
    if v is None:
        return []
    if isinstance(v, (list, tuple)):
        return [str(x).strip() for x in v if str(x).strip()]
    return [x.strip() for x in re.split(r"[;,、]\s*", str(v)) if x.strip()]


def build_record(md_path: Path):
    raw = md_path.read_text(encoding="utf-8", errors="replace")
    fm, body = split_frontmatter(raw)
    title = (fm.get("title") or first_heading(body) or md_path.stem).strip().strip('"')
    authors = as_list(fm.get("authors"))
    if not authors:
        m = re.search(r"^\|\s*作者\s*\|([^|]*)\|", body, re.M)
        if m:
            v = m.group(1).strip()
            if v and v not in ("—", "-", "–", "ー"):
                authors = as_list(v)
    year = str(fm.get("year") or "").strip()
    if not re.fullmatch(r"\d{4}", year):
        year = ""
    if not year:
        m = re.search(r"^\|\s*出处\s*\|([^|]*)\|", body, re.M)
        if m:
            y = re.findall(r"(19|20)\d{2}", m.group(1))
            hit = re.search(r"\b((?:19|20)\d{2})\b", m.group(1))
            if hit and 1950 <= int(hit.group(1)) <= 2030:
                year = hit.group(1)
    venue = str(fm.get("venue") or "").strip()
    doi = str(fm.get("doi") or "").strip()
    arxiv = str(fm.get("arxiv") or "").strip()
    finding = str(fm.get("key_finding") or "").strip()
    if not finding:
        m = re.search(r">\s*\[!abstract\][^\n]*\n((?:>\s?.*\n?)+)", body)
        if m:
            finding = " ".join(l.lstrip("> ").strip() for l in m.group(1).splitlines()).strip()

    kws = []
    for k in as_list(fm.get("tags")) + as_list(fm.get("method_family")) \
            + as_list(fm.get("application")) + as_list(fm.get("domain")):
        if k.lower() not in ("paper", "import") and k not in kws:
            kws.append(k)

    atype = "CONF" if any(c in venue.lower() for c in CONF_KW) else "JOUR"
    attach = resolve_attachment(body, arxiv)
    note = body.strip()
    if len(note) > 18000:
        note = note[:18000] + "\n…（正文过长已截断，完整版见笔记文件）"

    return {
        "src": str(md_path.relative_to(VAULT)),
        "TY": atype, "TI": title, "AU": authors, "PY": year, "JO": venue,
        "DO": doi, "ARXIV": arxiv, "AB": finding, "KW": kws,
        "N1": note, "L1": str(attach) if attach else "",
        "HAS_PDF": bool(attach),
    }


def ris_text(rec):
    def esc(s):
        return re.sub(r"\s*\n\s*", " ", str(s)).strip()
    lines = [f"TY  - {rec['TY']}", f"TI  - {esc(rec['TI'])}"]
    for a in rec["AU"]:
        lines.append(f"AU  - {esc(a)}")
    if rec["PY"]:
        lines += [f"PY  - {rec['PY']}", f"Y1  - {rec['PY']}"]
    if rec["JO"]:
        lines.append(f"JO  - {esc(rec['JO'])}")
    if rec["DO"]:
        lines.append(f"DO  - {rec['DO']}")
    if rec["ARXIV"]:
        lines.append(f"UR  - https://arxiv.org/abs/{rec['ARXIV']}")
    if rec["AB"]:
        lines.append(f"AB  - {esc(rec['AB'])}")
    for k in rec["KW"]:
        lines.append(f"KW  - {esc(k)}")
    if rec["L1"]:
        lines.append(f"L1  - {rec['L1']}")
    lines.append(f"N2  - 笔记来源: {rec['src']}")
    # 正文多行原样保留（RIS 允许续行）
    body = rec["N1"].replace("\r\n", "\n")
    lines.append("N1  - " + body.split("\n")[0])
    for ln in body.split("\n")[1:]:
        lines.append(ln if ln.strip() else "")
    lines.append("ER  - ")
    return "\r\n".join(lines) + "\r\n"


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    recs, seen, dups = [], {}, []
    for d in SRC_DIRS:
        for p in sorted((VAULT / d).glob("*.md")):
            r = build_record(p)
            key = re.sub(r"\W+", "", r["TI"].lower())
            if key in seen:
                dups.append((r["TI"], str(p.name), seen[key]))
                continue
            seen[key] = r["src"]
            recs.append(r)

    payload = "\r\n".join(ris_text(r) for r in recs)
    utf8 = OUT_DIR / "小样本学习论文_NoteExpress.ris"
    gbk = OUT_DIR / "小样本学习论文_NoteExpress_GBK.ris"
    utf8.write_text(payload, encoding="utf-8", newline="")
    gbk.write_text(payload, encoding="gbk", errors="replace", newline="")

    manifest = OUT_DIR / "导入清单.json"
    manifest.write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding="utf-8")

    n = len(recs)
    print(f"记录数: {n}")
    print(f"有 PDF 附件: {sum(1 for r in recs if r['HAS_PDF'])}")
    print(f"缺年份: {sum(1 for r in recs if not r['PY'])}  "
          f"缺作者: {sum(1 for r in recs if not r['AU'])}  "
          f"缺 DOI: {sum(1 for r in recs if not r['DO'])}")
    print(f"去重丢弃: {len(dups)} 条")
    for t, f, src in dups:
        print(f"  - [{t[:40]}] 丢弃 {f[:30]}  (保留 {src[:30]})")
    print(f"\n输出:\n  {utf8}\n  {gbk}\n  {manifest}")


if __name__ == "__main__":
    main()
