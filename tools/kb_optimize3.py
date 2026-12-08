# -*- coding: utf-8 -*-
"""kb_optimize3.py — 消解 30 Concepts 与 40 Domains 的五对同名节点"""
import os, re

VAULT = r"D:\aaafslearning_new\vault"
DOM = os.path.join(VAULT, "40 Domains")
NAMES = ["医疗健康", "机器人操作", "物理推理", "自动驾驶", "软件工程"]

LOG = []

# 1 重命名领域文件
for n in NAMES:
    p = os.path.join(DOM, n + ".md")
    np = os.path.join(DOM, n + "（领域）.md")
    if os.path.exists(p) and not os.path.exists(np):
        os.rename(p, np)
        LOG.append("重命名 40 Domains/%s.md → %s（领域）.md" % (n, n))

# 2 论文卡片里的引用一律理解为「领域」
for folder in ("10 Papers", "11 Imported Papers", "20 Methods", "50 Notes", "60 Reviews"):
    d = os.path.join(VAULT, folder)
    if not os.path.isdir(d):
        continue
    for fn in os.listdir(d):
        if not fn.endswith(".md"):
            continue
        p = os.path.join(d, fn)
        t = open(p, encoding="utf-8").read()
        orig = t
        for n in NAMES:
            t = t.replace("[[%s]]" % n, "[[%s（领域）]]" % n)
        if t != orig:
            open(p, "w", encoding="utf-8").write(t)
            LOG.append("更新引用 %s/%s" % (folder, fn[:26]))

# 3 首页只改「按应用领域」小节
hp = os.path.join(VAULT, "🏠 首页.md")
t = open(hp, encoding="utf-8").read()
lines = t.splitlines()
in_dom = False
for i, line in enumerate(lines):
    if line.strip() == "## 按应用领域":
        in_dom = True
        continue
    if in_dom and line.startswith("## "):
        in_dom = False
    if in_dom:
        for n in NAMES:
            lines[i] = lines[i].replace("[[%s]]" % n, "[[%s（领域）]]" % n)
t2 = "\n".join(lines)
if t2 != t:
    open(hp, "w", encoding="utf-8").write(t2)
    LOG.append("更新首页「按应用领域」小节")

print("\n".join(LOG))
print("共 %d 处" % len(LOG))
