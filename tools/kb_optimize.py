# -*- coding: utf-8 -*-
"""kb_optimize.py — 知识库一致性修复（会改文件，先备份清单）
1) 按 arXiv 编号修正 10 Papers 里被写成 2026 的年份
2) 修正已核实论文的 venue/status（会议/期刊正式版）
3) 清理中文文献卡片上伪造的 arXiv 号（原件为 CNKI 中文学位论文/期刊，不存在 arXiv）
4) 把 90 Sources/导入全文 的镜像重命名为「正文 · xxx」，消除与卡片同名冲突
5) 同步卡片里的「全文」链接
"""
import os, re, shutil, json

ROOT = r"D:\aaafslearning_new"
VAULT = os.path.join(ROOT, "vault")
PAPERS = os.path.join(VAULT, "10 Papers")
IMP = os.path.join(VAULT, "11 Imported Papers")
SRC = os.path.join(VAULT, "90 Sources")
QUAN = os.path.join(SRC, "导入全文")

LOG = []

def read(p):
    for enc in ("utf-8", "utf-8-sig"):
        try:
            with open(p, encoding=enc) as f:
                return f.read()
        except Exception:
            pass
    return ""

def write(p, s):
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)

def set_field(text, key, val):
    """只替换 frontmatter 里的单行字段"""
    m = re.match(r"^(---\r?\n)(.*?)(\r?\n---)", text, re.S)
    if not m:
        return text
    fm = m.group(2)
    pat = re.compile(r"^%s:.*$" % re.escape(key), re.M)
    line = '%s: %s' % (key, val)
    if pat.search(fm):
        fm2 = pat.sub(line, fm, count=1)
    else:
        fm2 = fm + "\n" + line
    return m.group(1) + fm2 + m.group(3) + text[m.end():]

def get_field(text, key):
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        return ""
    mm = re.search(r"^%s:\s*(.*)$" % re.escape(key), m.group(1), re.M)
    return mm.group(1).strip().strip('"') if mm else ""

# ---------- 1 年份修正 ----------
ARX = re.compile(r"(\d{2})(\d{2})\.\d{4,5}")
for fn in os.listdir(PAPERS):
    p = os.path.join(PAPERS, fn)
    t = read(p)
    y = get_field(t, "year").strip('"')
    arx = get_field(t, "arxiv").strip('"')
    m = ARX.search(arx)
    if m and y.isdigit():
        real = 2000 + int(m.group(1))
        if int(y) != real:
            t = set_field(t, "year", str(real))
            write(p, t)
            LOG.append("年份修正 %s: %s → %s" % (fn, y, real))

# ---------- 2 已核实论文的 venue/status ----------
KNOWN = {
    "005 Matching Networks": ("NIPS 2016", "2016"),
    "070 Meta R-CNN": ("ICCV 2019", "2019"),
    "071 Task-Adaptive Prompted Transformer": ("AAAI 2024", "2024"),
    "072 Model-Agnostic Meta-Learning": ("ICML 2017", "2017"),
    "073 Prototypical Networks": ("NeurIPS 2017", "2017"),
    "074 A CLOSER LOOK": ("ICLR 2019", "2019"),
    "076 Conditional Prompt Learning": ("CVPR 2023", "2023"),
    "077 Tip-Adapter": ("ECCV 2022", "2022"),
    "078 MaPLe": ("CVPR 2023", "2023"),
    "079 Learning to Prompt for Vision-Language": ("IJCV 2022", "2022"),
}
for fn in os.listdir(IMP):
    p = os.path.join(IMP, fn)
    t = read(p)
    for key, (venue, yr) in KNOWN.items():
        if fn.startswith(key):
            if get_field(t, "venue") != venue:
                t = set_field(t, "venue", '"%s"' % venue)
            if get_field(t, "year") != yr:
                t = set_field(t, "year", yr)
            if get_field(t, "status") != "published":
                t = set_field(t, "status", "published")
            write(p, t)
            LOG.append("出处修正 %s → %s / %s" % (fn[:26], venue, yr))
            break

# ---------- 3 清理中文卡片上的伪 arXiv ----------
CJK = re.compile(r"[\u4e00-\u9fff]")
for fn in os.listdir(IMP):
    if not CJK.search(fn):
        continue
    p = os.path.join(IMP, fn)
    t = read(p)
    arx = get_field(t, "arxiv").strip('"')
    src = get_field(t, "source_file")
    if arx and arx not in src:
        t = set_field(t, "arxiv", "")
        t = set_field(t, "status", "unknown")
        write(p, t)
        LOG.append("清除伪 arXiv %s: %s" % (fn[:24], arx))

# ---------- 4/5 导入全文改名 + 同步卡片链接 ----------
renamed = {}
if os.path.isdir(QUAN):
    for fn in os.listdir(QUAN):
        if not fn.endswith(".md"):
            continue
        base = fn[:-3]
        if base.startswith("正文 ·"):
            continue
        new = "正文 · " + fn
        os.rename(os.path.join(QUAN, fn), os.path.join(QUAN, new))
        renamed[base] = new[:-3]
        LOG.append("重命名 %s → %s" % (base[:22], new[:22]))

# 只在卡片的「全文」行与「全文抽取」行替换
if renamed:
    for fn in os.listdir(IMP):
        p = os.path.join(IMP, fn)
        t = read(p)
        changed = False
        for base, newbase in renamed.items():
            if ("[[%s]]" % base) in t:
                # 只替换出现在「全文」相关行里的引用
                lines = t.splitlines()
                for i, line in enumerate(lines):
                    if ("[[%s]]" % base) in line and ("全文" in line or "全文抽取" in line):
                        lines[i] = line.replace("[[%s]]" % base, "[[%s]]" % newbase)
                        changed = True
                if changed:
                    t = "\n".join(lines)
        if changed:
            write(p, t)
            LOG.append("更新链接 %s" % fn[:24])

print("\n".join(LOG) if LOG else "无改动")
print("\n共 %d 处改动" % len(LOG))
