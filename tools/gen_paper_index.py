import os, re, json, collections

V = r"D:/aaafslearning_new/vault"
ATT = os.path.join(V, "_attachments")
OUT = os.path.join(V, "📄 论文原件.md")

ROUTE_NAME = {
    "Metric-based": "Metric-based 度量学习",
    "Optimization-based": "Optimization-based 优化基础",
    "Model-based": "Model-based 模型与上下文",
    "Generation-based": "Generation-based 生成式增强",
}
ROUTE_ORDER = ["Metric-based", "Optimization-based", "Model-based", "Generation-based"]


def fm(s, k):
    m = re.search(rf'^{k}:[ \t]*(.*)$', s, re.M)
    v = m.group(1).strip().strip('"') if m else ""
    return v if not v.startswith(("venue:", "arxiv:", "doi:")) else ""


def _n(x):
    m = re.match(r"\d+", str(x) or "")
    return int(m.group(0)) if m else 0


def resolve(sf):
    if not sf:
        return ""
    for c in (os.path.join(ATT, "小样本学习论文", sf), os.path.join(ATT, sf)):
        if os.path.isfile(c):
            return os.path.relpath(c, V).replace("\\", "/")
    return ""


rows = []
for d in ["10 Papers", "11 Imported Papers"]:
    for fn in sorted(os.listdir(os.path.join(V, d))):
        if not fn.endswith(".md"):
            continue
        s = open(os.path.join(V, d, fn), encoding="utf-8", errors="ignore").read()
        rel = resolve(fm(s, "source_file"))
        rows.append({
            "card": fn[:-3],
            "dir": d,
            "title": fm(s, "title"),
            "year": fm(s, "year"),
            "route": fm(s, "method_family"),
            "arxiv": fm(s, "arxiv"),
            "rel": rel,
            "size": os.path.getsize(os.path.join(V, rel)) if rel else 0,
            "ext": os.path.splitext(rel)[1].lower().lstrip(".") if rel else "",
        })

have = [r for r in rows if r["rel"]]
tot = sum(r["size"] for r in have)
exts = collections.Counter(r["ext"].upper() for r in have)

L = []
L.append("---")
L.append("type: index")
L.append('title: "论文原件"')
L.append("tags: [index, 原件, pdf]")
L.append("---")
L.append("")
L.append("# 论文原件")
L.append("")
L.append("> [!tip] 怎么看")
L.append("> **① 在卡片里直接读（推荐）**：打开任意论文卡片，「元信息」下面有一块 **📄 展开原文**，点一下 PDF 就嵌在笔记里显示，边看边往下写笔记，不切窗口。")
L.append(">")
L.append("> **② 在这页找**：点表里的 **📄 打开**，PDF 会在 Obsidian 里单独开一页；`Ctrl+点击` 可固定在右侧分栏，左右对照。")
L.append(">")
L.append("> 原件都存在 `_attachments/小样本学习论文/科研/` 下，保持你原来的周次目录（第一周…第八周）；后来从 arXiv 补下的 27 篇在 `调研报告论文/`。")
L.append(">")
L.append("> 想按「哪篇讲了什么」挑，去 [[论文适用性判断]]；想按路线选型，去 [[方法优缺点总览]]。")
L.append("")
L.append("> [!info] 规模")
L.append(f"> **{len(rows)} 篇** 论文 · **{len(have)} 份** 原件 · 共 **{tot/1e6:.0f} MB**")
L.append(">")
L.append("> 格式：" + " / ".join(f"{k} {v} 份" for k, v in exts.most_common()))
L.append(">")
L.append("> 其中 **CAJ / EPUB 不能直接在 Obsidian 里预览**（Obsidian 只认 PDF），要用知网阅读器或电子书阅读器打开，见文末说明。")
L.append("")
L.append("---")
L.append("")

by_route = collections.defaultdict(list)
for r in rows:
    by_route[r["route"] or "未分类"].append(r)

for route in ROUTE_ORDER + [k for k in by_route if k not in ROUTE_ORDER]:
    if route not in by_route:
        continue
    items = sorted(by_route[route], key=lambda x: (_n(x["year"]), _n(x["card"])))
    name = ROUTE_NAME.get(route, route)
    n_have = sum(1 for r in items if r["rel"])
    L.append(f"## [[{name}]]")
    L.append("")
    L.append(f"*{len(items)} 篇，{n_have} 份原件*")
    L.append("")
    L.append("| 论文 | 年 | 原件 | 格式 | 大小 |")
    L.append("| :--- | :-- | :--- | :-- | --: |")
    for r in items:
        if r["rel"]:
            link = f"[[{r['rel']}\\|📄 打开]]"
            L.append(f"| [[{r['card']}]] | {r['year']} | {link} | {r['ext'].upper()} | {r['size']/1e6:.1f} MB |")
        else:
            L.append(f"| [[{r['card']}]] | {r['year']} | — | — | — |")
    L.append("")

nofile = [r for r in rows if not r["rel"]]
if nofile:
    L.append("## 暂缺原件")
    L.append("")
    L.append("| 论文 | 年 | 说明 |")
    L.append("| :--- | :-- | :--- |")
    for r in nofile:
        L.append(f"| [[{r['card']}]] | {r['year']} | 卡片由调研报告拆出，原件未获取 |")
    L.append("")

# 按原始目录
L.append("## 打不开的格式怎么办")
L.append("")
bad = [r for r in have if r["ext"] in ("caj", "epub")]
if bad:
    L.append("| 论文 | 格式 | 原件 | 打开方式 |")
    L.append("| :--- | :-- | :--- | :--- |")
    for r in bad:
        how = "知网阅读器（CAJViewer）" if r["ext"] == "caj" else "电子书阅读器（Calibre / Apple Books）"
        L.append(f"| [[{r['card']}]] | {r['ext'].upper()} | [[{r['rel']}\\|打开]] | {how} |")
    L.append("")
    L.append("> Obsidian 的阅读器只支持 PDF。这几份要么用外部软件看，要么在知网/出版社导出 PDF 后替换原件。")
else:
    L.append("全部原件均为 Obsidian 可直接预览的格式。")
L.append("")

L.append("## 附：原件目录一览")
L.append("")
L.append("| 目录 | 文件数 | 体积 |")
L.append("| :--- | --: | --: |")
byd = collections.defaultdict(lambda: [0, 0])
for dp, dn, fs in os.walk(ATT):
    if not fs:
        continue
    rel = os.path.relpath(dp, ATT).replace("\\", "/")
    byd[rel][0] += len(fs)
    byd[rel][1] += sum(os.path.getsize(os.path.join(dp, f)) for f in fs)
for k in sorted(byd):
    n, b = byd[k]
    L.append(f"| `_attachments/{k}` | {n} | {b/1e6:.0f} MB |")
L.append("")

open(OUT, "w", encoding="utf-8", newline="\n").write("\n".join(L))
print("写入", OUT, len(L), "行")
print("论文", len(rows), "有原件", len(have), "缺", len(nofile), f"合计 {tot/1e6:.0f}MB")
for r in nofile:
    print("  缺:", r["card"])
