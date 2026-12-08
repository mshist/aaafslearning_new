# -*- coding: utf-8 -*-
"""build_indexes.py — 从 frontmatter 生成「论文索引」与「概念索引」（2026-11-30）"""
import re
from pathlib import Path
from collections import Counter

V = Path(r"D:\aaafslearning_new\vault")
PAP = V / "10 Papers"
IMP = V / "11 Imported Papers"


def fm(t):
    m = re.match(r"^---\r?\n(.*?)\r?\n---", t, re.S)
    d = {}
    if m:
        for line in m.group(1).splitlines():
            mm = re.match(r"^([A-Za-z_][\w-]*)[ \t]*:[ \t]*(.*)$", line)
            if mm:
                d[mm.group(1)] = mm.group(2).strip()
    return d


def unq(s):
    return s.strip('"').strip()


def collect(folder):
    rows = []
    for p in sorted(folder.glob("*.md")):
        f = fm(p.read_text(encoding="utf-8"))
        num = re.search(r"^(\d+)", p.name)
        rows.append(dict(
            name=p.stem,
            num=int(num.group(1)) if num else 999,
            year=unq(f.get("year", "")),
            route=unq(f.get("method_family", "")).replace("-based", ""),
            finding=unq(f.get("key_finding", "")),
            method=unq(f.get("core_method", "")),
            status=unq(f.get("read_status", "")) or "未读",
            app=unq(f.get("application", "[]")),
        ))
    rows.sort(key=lambda r: (r["num"], r["name"]))
    return rows


rep = collect(PAP)
imp = collect(IMP)

out = [
    "---", "type: index", "title: 论文索引", "tags: [index]", "created: 2026-11-30", "---", "",
    f"# 论文索引（{len(rep) + len(imp)} 篇）", "",
    "> 由 `tools/build_indexes.py` 从卡片 frontmatter 生成，**不要手改**；改卡后重跑即可。",
    "> 需要排序、筛选、看板，用 [[📊 论文方法数据库.base|📊 论文方法数据库]]。",
    "",
    f"## 10 Papers 卡片（{len(rep)} 篇：27 报告派生未核验 + 3 原文核验 primary-verified）",
    "",
    "| # | 论文 | 年 | 路线 | 核心结论 | 状态 |",
    "| :-- | :--- | :-- | :-- | :--- | :-- |",
]
for r in rep:
    out.append("| %d | [[%s]] | %s | %s | %s | %s |" % (
        r["num"], r["name"], r["year"] or "待核", r["route"], r["finding"], r["status"]))

out += ["", f"## 导入卡（{len(imp)} 篇 · 2026-11-29 批量入库）", "",
        "| # | 论文 | 年 | 路线 | 应用 | 一句话方法 | 状态 |",
        "| :-- | :--- | :-- | :-- | :-- | :--- | :-- |"]
for r in imp:
    app = r["app"].strip("[]").replace('"', "") or "—"
    out.append("| %03d | [[%s]] | %s | %s | %s | %s | %s |" % (
        r["num"], r["name"], r["year"] or "待核", r["route"], app,
        r["method"] or r["finding"], r["status"]))

out += ["", "## 说明", "",
        "- 报告派生的 27 张：年份与出处已按 arXiv 编号核对，但**结论与百分比仍来自未核验的调研报告**，引用前回原文。",
        "- 导入的 42 张：结论取自原文摘要首句，未逐段精读；中文 CAJ 扫描件（017/028/029/032）未抽到正文。",
        "- 阅读状态在卡片 frontmatter 的 `read_status` 里改（未读 / 在读 / 读完），改完重跑本脚本与 `.base` 同步。"]

(V / "📚 论文索引.md").write_text("\n".join(out), encoding="utf-8")

concepts = sorted(p.stem for p in (V / "30 Concepts").glob("*.md") if p.stem != "概念索引")
cnt = Counter()
texts = [p.read_text(encoding="utf-8") for folder in (PAP, IMP) for p in folder.glob("*.md")]
for c in concepts:
    for t in texts:
        if "[[%s]]" % c in t or "[[%s|" % c in t:
            cnt[c] += 1

c_out = ["---", "type: index", "title: 概念索引", "tags: [index]", "created: 2026-11-30", "---", "",
         "# 概念索引（%d 个）" % len(concepts), "",
         "> 由 `tools/build_indexes.py` 生成。括号内是 69 张论文卡里引用该概念的篇数。",
         "> 篇数少的概念不是没用，而是只在一两篇里出现——正好是「它为什么会出现在那里」值得写一句的地方。", "",
         "| 概念 | 篇数 | 概念 | 篇数 |", "| :--- | --: | :--- | --: |"]
half = (len(concepts) + 1) // 2
for i in range(half):
    a = concepts[i]
    b = concepts[i + half] if i + half < len(concepts) else None
    left = "| [[%s]] | %d " % (a, cnt[a])
    right = ("| [[%s]] | %d |" % (b, cnt[b])) if b else "| | |"
    c_out.append(left + right)
c_out += ["", "## 只被 1 篇引用的概念", "",
          "、".join("[[%s]]" % c for c in concepts if cnt[c] <= 1) or "—"]
(V / "30 Concepts" / "概念索引.md").write_text("\n".join(c_out), encoding="utf-8")

print("报告卡 %d 篇 / 导入卡 %d 篇；概念 %d 个（引用<=1 的 %d 个）"
      % (len(rep), len(imp), len(concepts), sum(1 for c in concepts if cnt[c] <= 1)))
