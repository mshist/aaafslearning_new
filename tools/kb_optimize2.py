# -*- coding: utf-8 -*-
"""kb_optimize2.py — 定向修正（白名单制，不做启发式猜测）"""
import os, re

VAULT = r"D:\aaafslearning_new\vault"
IMP = os.path.join(VAULT, "11 Imported Papers")

def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

def write(p, s):
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)

def set_field(text, key, val):
    m = re.match(r"^(---\r?\n)(.*?)(\r?\n---)", text, re.S)
    if not m:
        return text
    fm = m.group(2)
    pat = re.compile(r"^%s:.*$" % re.escape(key), re.M)
    line = "%s: %s" % (key, val)
    fm2 = pat.sub(line, fm, count=1) if pat.search(fm) else fm + "\n" + line
    return m.group(1) + fm2 + m.group(3) + text[m.end():]

LOG = []

# ---- 明确可判定的修正：(文件名前缀, 字段, 值) ----
FIX = [
    # CoOp 真实 arXiv 号是 2109.01134（原卡写的 2108.07258 是别的论文）
    ("079 Learning to Prompt", "arxiv", "2109.01134"),
    # TAPT 是 AAAI 2024 正式论文，没有对应 arXiv 版本，原号 2001.07926 是错的
    ("071 Task-Adaptive Prompted", "arxiv", ""),
    # 075 是「研读报告」而非论文，重分类
    ("075 Task-Adaptive Prompted", "type", "note"),
    ("075 Task-Adaptive Prompted", "status", "report"),
    ("075 Task-Adaptive Prompted", "arxiv", ""),
    ("075 Task-Adaptive Prompted", "year", ""),
    # 1409.1556 是 VGG16（Very Deep ConvNets），被错挂到 Dual Adaptive 及其译文上
    ("049 （中译）译文_Dual", "arxiv", ""),
    ("049 （中译）译文_Dual", "year", ""),
    ("049 （中译）译文_Dual", "status", "unknown"),
    ("062 Dual Adaptive", "arxiv", ""),
    ("062 Dual Adaptive", "year", ""),
    ("062 Dual Adaptive", "status", "unknown"),
]

# 中文文献：清掉伪 arXiv 后，同步把 venue 改成 CNKI，避免"arXiv 预印本"残留
CN_IMP = ["003 ", "004 ", "012 ", "024 ", "031 ", "053 ", "055 ", "057 "]

for fn in os.listdir(IMP):
    p = os.path.join(IMP, fn)
    t = read(p)
    hit = False
    for prefix, key, val in FIX:
        if fn.startswith(prefix):
            t = set_field(t, key, val)
            hit = True
            LOG.append("%s ← %s=%s" % (fn[:22], key, val or "(空)"))
    for prefix in CN_IMP:
        if fn.startswith(prefix):
            t = set_field(t, "venue", '"CNKI 中文文献（年份待核）"')
            t = set_field(t, "year", "")
            hit = True
            LOG.append("%s ← venue=CNKI / year 清空" % fn[:22])
    if hit:
        write(p, t)

print("共 %d 处" % len(LOG))
print("\n".join(LOG[:40]))
