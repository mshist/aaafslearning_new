# -*- coding: utf-8 -*-
import os, re

VAULT = r"D:\aaafslearning_new\vault"
IMP = os.path.join(VAULT, "11 Imported Papers")
QUAN = os.path.join(VAULT, "90 Sources", "导入全文")
OUT = r"D:\aaafslearning_new\_digest.md"

def fm(t):
    m = re.match(r"^---\r?\n(.*?)\r?\n---", t, re.S)
    d = {}
    if m:
        for line in m.group(1).splitlines():
            mm = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
            if mm:
                d[mm.group(1)] = mm.group(2).strip().strip('"')
    return d

def section(t, name):
    m = re.search(r"^##\s+" + re.escape(name) + r"\s*\n(.*?)(?=^##\s+)", t, re.S | re.M)
    return m.group(1).strip() if m else ""

rows = []
for fn in sorted(os.listdir(IMP)):
    if not fn.endswith(".md"):
        continue
    p = os.path.join(IMP, fn)
    t = open(p, encoding="utf-8").read()
    if "自动入库，未做人工提炼" not in t and "| 作者 | — |" not in t:
        continue
    f = fm(t)
    abstract = section(t, "摘要（原文）")
    abstract = re.sub(r"\s+", " ", abstract)[:420]

    q = os.path.join(QUAN, "正文 · " + fn)
    heads = []
    first = ""
    if os.path.exists(q):
        qt = open(q, encoding="utf-8", errors="replace").read()
        for m in re.finditer(r"^#{2,3}\s+(.+)$", qt, re.M):
            h = m.group(1).strip()
            if re.search(r"(方法|Method|Approach|Framework|Proposed|模型|算法|网络|架构)", h, re.I):
                heads.append(h)
            if len(heads) >= 3:
                break
        if heads:
            mm = re.search(r"^#{2,3}\s+" + re.escape(heads[0]) + r"\s*\n(.*?)(?=^#{2,3}\s+)", qt, re.S | re.M)
            if mm:
                first = re.sub(r"\s+", " ", mm.group(1))[:300]

    rows.append((fn[:-3], f.get("year", "") or "—", f.get("venue", "") or "—", abstract, heads, first))

L = ["# 方法要点素材（%d 篇）\n" % len(rows)]
for name, year, venue, ab, heads, first in rows:
    L.append("## " + name + " | " + year + " | " + venue)
    L.append("摘要: " + (ab or "（无）"))
    if heads:
        L.append("方法小节: " + " / ".join(heads))
        if first:
            L.append("首段: " + first)
    L.append("")

open(OUT, "w", encoding="utf-8").write("\n".join(L))
print("写出", OUT, len(rows), "篇")
