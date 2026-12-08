# -*- coding: utf-8 -*-
"""build_import_index.py — 从 11 Imported Papers 的 frontmatter 生成「导入总表」"""
import os, re, datetime

VAULT = r"D:\aaafslearning_new\vault"
IMP = os.path.join(VAULT, "11 Imported Papers")
OUT = os.path.join(VAULT, "导入总表 2026-11-29.md")

def fm(text):
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    d = {}
    if not m:
        return d
    for line in m.group(1).splitlines():
        mm = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if mm:
            d[mm.group(1)] = mm.group(2).strip().strip('"')
    return d

rows = []
for fn in sorted(os.listdir(IMP)):
    if not fn.endswith(".md"):
        continue
    t = open(os.path.join(IMP, fn), encoding="utf-8").read()
    f = fm(t)
    num = fn.split(" ")[0]
    title = f.get("title", fn[:-3])
    year = f.get("year", "") or "—"
    venue = f.get("venue", "") or "—"
    fam = f.get("method_family", "") or "—"
    status = f.get("status", "") or "—"
    typ = f.get("type", "")
    rows.append(dict(num=num, file=fn[:-3], title=title, year=year,
                     venue=venue, fam=fam, status=status, typ=typ))

stat = {}
for r in rows:
    stat[r["status"]] = stat.get(r["status"], 0) + 1

L = []
A = L.append
A("---")
A('type: index')
A('title: "导入总表 2026-11-29"')
A("tags: [index, import]")
A("created: 2026-11-30")
A("---")
A("")
A("# 导入总表 2026-11-29")
A("")
A("> [!info] 说明")
A(f"> 本地文献批量入库的**总索引**，共 **{len(rows)}** 张卡片。本页由 `tools/build_import_index.py` 从卡片 frontmatter 自动生成，改卡片后重跑即可同步。")
A(f"> 状态分布：" + "、".join(f"{k} {v}" for k, v in sorted(stat.items())))
A("")
A("| # | 卡片 | 年 | 出处 | 技术路线 | 状态 |")
A("| :-- | :--- | :-- | :--- | :--- | :--- |")
for r in rows:
    title = r["title"].replace("|", "\\|")
    venue = r["venue"].replace("|", "\\|")
    A(f'| {r["num"]} | [[{r["file"]}\\|{title[:38]}]] | {r["year"]} | {venue[:34]} | {r["fam"]} | {r["status"]} |')
A("")
A("## 怎么用")
A("")
A("- 年 / 出处为 `—` 的，是原件未抽取文本或中文 CNKI 文献（原卡片的伪 arXiv 号已于 2026-11-30 清除）。")
A("- 全文镜像在 `90 Sources/导入全文/`，文件名统一加了 `正文 ·` 前缀，避免与卡片同名。")
A("- 阅读优先级见 [[00 阅读队列]]。")

open(OUT, "w", encoding="utf-8").write("\n".join(L))
print(f"已生成 {OUT}，{len(rows)} 行")
