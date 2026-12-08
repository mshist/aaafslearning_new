# -*- coding: utf-8 -*-
"""知识库体检脚本（只读，不改任何文件）
用法: python tools/kb_audit.py
输出: 知识库体检报告.md（项目根目录）
"""
import os, re, json, collections, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAULT = os.path.join(ROOT, "vault")
ATT = os.path.join(VAULT, "_attachments")

FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
LINK_RE = re.compile(r"\[\[([^\]\|#]+)(?:#[^\]\|]*)?(?:\|[^\]]*)?\]\]")
ARXIV_RE = re.compile(r"(\d{2})(\d{2})\.\d{4,5}")


def read(p):
    for enc in ("utf-8", "utf-8-sig", "gbk"):
        try:
            with open(p, encoding=enc) as f:
                return f.read()
        except Exception:
            continue
    return ""


def parse_fm(text):
    m = FM_RE.match(text)
    if not m:
        return {}
    d = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        d[k.strip()] = v.strip().strip('"').strip("'")
    return d


def main():
    mds = []
    for dirpath, dirnames, filenames in os.walk(VAULT):
        if ".obsidian" in dirpath or ".trash" in dirpath:
            continue
        for fn in filenames:
            if fn.endswith(".md"):
                mds.append(os.path.join(dirpath, fn))

    rel = lambda p: os.path.relpath(p, VAULT).replace("\\", "/")
    basename = lambda p: os.path.splitext(os.path.basename(p))[0]

    docs = {}
    for p in mds:
        t = read(p)
        docs[p] = {"rel": rel(p), "base": basename(p), "text": t, "fm": parse_fm(t)}

    # 基名索引
    base_map = collections.defaultdict(list)
    for p, d in docs.items():
        base_map[d["base"]].append(p)

    # 全部文件（含附件）的相对路径与基名，用于判定 [[xx.pdf]] 这类链接
    all_paths = set()
    all_names = set()
    for dirpath, dirnames, filenames in os.walk(VAULT):
        if ".obsidian" in dirpath:
            continue
        for fn in filenames:
            relp = os.path.relpath(os.path.join(dirpath, fn), VAULT).replace("\\", "/")
            all_paths.add(relp)
            all_names.add(fn)

    # 1 重复标题
    titles = collections.defaultdict(list)
    for p, d in docs.items():
        if d["fm"].get("type") == "paper":
            t = d["fm"].get("title", "").strip().lower()
            if t:
                titles[t].append(p)

    dup_title = {k: v for k, v in titles.items() if len(v) > 1}

    # 2 同名文件（不同目录）
    same_name = {k: v for k, v in base_map.items() if len(v) > 1}

    # 3 断链
    broken = collections.Counter()
    broken_examples = collections.defaultdict(list)
    for p, d in docs.items():
        for m in LINK_RE.finditer(d["text"]):
            target = m.group(1).strip().rstrip("\\").strip()
            if not target or target.startswith("#"):
                continue
            key = target.split("/")[-1]
            if key in base_map or key in all_names:
                continue
            if key + ".md" in all_names:
                continue
            if target in all_paths or (target + ".md") in all_paths:
                continue
            broken[target] += 1
            if len(broken_examples[target]) < 3:
                broken_examples[target].append(d["rel"])

    # 4 占位卡片（方法要点仍是自动生成的占位文本）
    placeholder = [
        p for p, d in docs.items()
        if "自动入库，未做人工提炼" in d["text"]
    ]
    # 4b 缺作者（元数据缺口，不算占位）
    missing_author = [
        p for p, d in docs.items()
        if d["fm"].get("type") == "paper" and d["fm"].get("authors", "[]") in ("[]", "")
    ]

    # 5 年份 vs arXiv
    year_bad = []
    for p, d in docs.items():
        fm = d["fm"]
        y = fm.get("year", "")
        src = fm.get("arxiv", "") or fm.get("venue", "") or ""
        m = ARXIV_RE.search(src)
        if m and y.isdigit():
            yy = int(m.group(1))
            real = 2000 + yy
            if int(y) != real:
                year_bad.append((d["rel"], fm.get("title", "")[:40], y, real, src[:30]))

    # 6 孤立附件
    all_text = "\n".join(d["text"] for d in docs.values())
    att_files = []
    for dirpath, dirnames, filenames in os.walk(ATT):
        for fn in filenames:
            att_files.append(os.path.join(dirpath, fn))
    att_rel = [os.path.relpath(p, VAULT).replace("\\", "/") for p in att_files]
    orphan = [r for r in att_rel if os.path.basename(r) not in all_text]

    # 7 文件类型统计
    ext = collections.Counter(os.path.splitext(p)[1].lower() for p in att_files)

    # 8 目录统计
    folders = collections.Counter(os.path.dirname(d["rel"]).split("/")[0] for d in docs.values())

    # 9 卡片状态
    status = collections.Counter(
        d["fm"].get("status", "(空)") for d in docs.values() if d["fm"].get("type") == "paper"
    )

    out = []
    A = out.append
    A("# 知识库体检报告")
    A("")
    A(f"> 生成时间：{datetime.datetime.now():%Y-%m-%d %H:%M} ｜ 只读扫描，未改动任何文件")
    A("")
    A("## 1 规模")
    A("")
    A(f"- Markdown 文档：**{len(mds)}** 篇")
    A(f"- 附件：**{len(att_files)}** 个，共 **{sum(os.path.getsize(p) for p in att_files)/1024/1024:.1f} MB**")
    A("")
    A("| 目录 | 文档数 |")
    A("| :--- | ---: |")
    for k, v in folders.most_common():
        A(f"| {k} | {v} |")
    A("")
    A("附件类型：" + "、".join(f"{k or '(无后缀)'} {v}" for k, v in ext.most_common()))
    A("")
    A("论文卡片状态：" + "、".join(f"{k} {v}" for k, v in status.most_common()))
    A("")

    A("## 2 重复论文（同一标题多张卡片）")
    A("")
    if dup_title:
        for t, ps in dup_title.items():
            A(f"- **{t}**")
            for p in ps:
                A(f"  - `{docs[p]['rel']}`")
    else:
        A("- 无")
    A("")

    A("## 3 同名文件冲突（双链解析不确定）")
    A("")
    if same_name:
        for k, ps in same_name.items():
            A(f"- `{k}`：{len(ps)} 处")
            for p in ps:
                A(f"  - `{docs[p]['rel']}`")
    else:
        A("- 无")
    A("")

    A("## 4 断链（Top 40）")
    A("")
    A(f"共 **{len(broken)}** 个无法解析的链接目标，合计 {sum(broken.values())} 次引用。")
    A("")
    A("| 目标 | 次数 | 出现位置 |")
    A("| :--- | ---: | :--- |")
    for t, c in broken.most_common(40):
        A(f"| {t} | {c} | {broken_examples[t][0]} |")
    A("")

    A("## 5 占位卡片（方法要点仍为自动生成）")
    A("")
    A(f"共 **{len(placeholder)}** 张。")
    A("")
    if not placeholder:
        A("- 无")
    for p in placeholder[:60]:
        A(f"- `{docs[p]['rel']}`")
    A("")

    A("## 5b 缺作者（frontmatter authors 为空）")
    A("")
    A(f"共 **{len(missing_author)}** 张；引用时需回原文补作者，阅读不受影响。")
    A("")
    for p in missing_author[:60]:
        A(f"- `{docs[p]['rel']}`")
    A("")

    A("## 6 年份与 arXiv 编号矛盾")
    A("")
    if year_bad:
        A("| 文件 | 标题 | 标注年 | arXiv 推得 | 依据 |")
        A("| :--- | :--- | ---: | ---: | :--- |")
        for r, t, y, real, s in year_bad:
            A(f"| {r} | {t} | {y} | {real} | {s} |")
    else:
        A("- 无")
    A("")

    A("## 7 孤立附件（未被任何文档引用）")
    A("")
    A(f"共 **{len(orphan)}** 个。")
    A("")
    for r in orphan[:60]:
        A(f"- `{r}`")
    A("")

    p = os.path.join(ROOT, "知识库体检报告.md")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print("\n".join(out[:60]))
    print(f"\n[已写入] {p}")


if __name__ == "__main__":
    main()
