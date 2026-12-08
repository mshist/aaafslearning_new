#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_cards.py — 从《2024-2026 小样本学习调研报告》生成 Obsidian 知识库卡片

输入: 工作区根目录下的调研报告 md
输出: vault/10 Papers, 20 Methods, 30 Concepts, 40 Domains, 90 Sources, 首页

设计原则: 所有卡片内容均来自报告原文, 不做任何推断性补充。
"""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VAULT = ROOT / "vault"
REPORT = ROOT / "2024-2026年小样本学习国际顶会及中科院一区期刊论文深度调研计划.md"

# ---------- 人工维护的映射表 (保证质量, 而非从正文猜测) ----------

SHORT = {
    1: "Good Enough Embedding", 2: "FewMMBench", 3: "FLARE", 4: "Cross-Modal Flows",
    5: "MPA", 6: "VISION", 7: "IMPRESS", 8: "Neural Force Field", 9: "NeuFS",
    10: "ACSESS", 11: "Compositional CFSL", 12: "Hebbian Memory Routing", 13: "IPEC",
    14: "SWIFT", 15: "Pain Assessment", 16: "Federated Seizure", 17: "SetFit Bug Report",
    18: "SAMPLE-SELECT", 19: "PointRFT", 20: "Skeleton GenAug", 21: "MobileVISTA",
    22: "Accident Anticipation", 23: "Less is More", 24: "ICL as Bayesian",
    25: "Meta-Sel", 26: "FairTPT", 27: "Clean-Label Backdoor",
}

METHOD_NODE = {
    "Metric-based": "Metric-based 度量学习",
    "Optimization-based": "Optimization-based 优化基础",
    "Model-based": "Model-based 模型与上下文",
    "Generation-based": "Generation-based 生成式增强",
}

METHOD_BLURB = {
    "Metric-based": "学习一个度量空间, 让同类样本靠近、异类远离, 分类时用最近邻/原型做非参数决策。代表: 原型网络、关系网络、匹配网络。",
    "Optimization-based": "关注\"如何用少量样本有效更新参数\", 包括元学习初始化(MAML 系)、参数高效微调、强化微调、样本选择策略。",
    "Model-based": "把小样本能力寄托在模型结构或预训练先验上, 典型是上下文学习(ICL)、提示调优、记忆增强、贝叶斯元学习。",
    "Generation-based": "用生成模型造出额外的支持样本或语义描述, 缓解支持集规模不足, 同时引入新的安全风险。",
}

DOMAINS = {
    "医疗健康": ["pain", "癫痫", "epilep", "clinical", "诊断"],
    "软件工程": ["bug report", "漏洞", "software"],
    "音频语音": ["audio", "音频", "声"],
    "三维点云": ["point cloud", "点云"],
    "动作识别": ["skeleton", "骨架", "action recognition"],
    "机器人操作": ["robot", "机器人", "manipulation"],
    "自动驾驶": ["driving", "自动驾驶", "accident", "事故"],
    "物理推理": ["physical", "物理", "force field"],
}

PAPER_DOMAIN = {
    8: "物理推理", 15: "医疗健康", 16: "医疗健康", 17: "软件工程",
    18: "音频语音", 19: "三维点云", 20: "动作识别", 21: "机器人操作", 22: "自动驾驶",
}

PAPER_CONCEPTS = {
    1: ["柏拉图表示假说", "DINOv2", "k-近邻分类", "PCA 与 ICA 流形细化"],
    2: ["上下文学习 ICL", "多模态大模型 MLLM", "思维链 CoT"],
    3: ["上下文学习 ICL", "指令优化"],
    4: ["流匹配 Flow Matching", "参数高效微调 PEFT", "跨模态对齐"],
    5: ["原型网络 Prototypical Networks", "多模态大模型 MLLM", "数据增强"],
    6: ["上下文学习 ICL", "图神经网络 GNN"],
    7: ["双曲空间 Hyperbolic Space", "扩散模型 Diffusion", "图神经网络 GNN"],
    8: ["神经常微分方程 NODE", "物理推理"],
    9: ["主动学习 Active Learning", "神经元内部表示"],
    10: ["主动学习 Active Learning", "样本选择"],
    11: ["组合泛化 Compositional Generalization", "持续学习"],
    12: ["赫布学习 Hebbian Learning", "Vision Transformer", "持续学习"],
    13: ["原型网络 Prototypical Networks", "测试时适应 TTA"],
    14: ["半监督学习", "视觉语言模型 VLM", "数据增强"],
    15: ["个性化模型", "医疗健康"],
    16: ["联邦学习 Federated Learning", "医疗健康"],
    17: ["对比学习 Contrastive Learning", "参数高效微调 PEFT", "软件工程"],
    18: ["音频表征", "分布外泛化 OOD"],
    19: ["强化微调 RFT", "点云表征"],
    20: ["数据增强", "骨架动作识别"],
    21: ["数据增强", "机器人操作"],
    22: ["数据增强", "自动驾驶"],
    23: ["信息论", "循环神经网络 RNN", "泛化理论"],
    24: ["上下文学习 ICL", "贝叶斯推断", "泛化理论"],
    25: ["上下文学习 ICL", "演示选择", "元学习"],
    26: ["测试时适应 TTA", "提示调优 Prompt Tuning", "公平性"],
    27: ["数据增强", "后门攻击", "AI 安全"],
}

CONCEPT_DEF = {
    "柏拉图表示假说": "同一概念在不同模态/任务下的最优表示是相通的, 因此一个足够好的通用嵌入可以跨任务复用, 无需针对任务重新训练。",
    "DINOv2": "Meta 提出的自监督视觉基础模型, 其特征在小样本场景下常被直接冻结使用。",
    "k-近邻分类": "最小假设的非参数分类器: 按特征距离取最近的 k 个支持样本投票。",
    "PCA 与 ICA 流形细化": "用主成分分析降维去冗余、独立成分分析增强判别性, 对冻结特征做后处理。",
    "上下文学习 ICL": "在推理时把少量示例直接放进提示, 模型不更新参数即完成新任务。",
    "多模态大模型 MLLM": "同时处理视觉与文本的大规模预训练模型, 是小样本提示学习的主要载体。",
    "思维链 CoT": "让模型显式输出中间推理步骤, 通常能提升复杂推理任务的准确率。",
    "指令优化": "不训练模型权重, 而是用搜索/反思的方式改写提示词本身。",
    "流匹配 Flow Matching": "把两个分布之间的变换建模为连续时间速度场的积分, 可多步精细对齐。",
    "参数高效微调 PEFT": "只更新少量附加参数(Adapter/LoRA/Prompt)来适配下游任务, 冻结主干。",
    "跨模态对齐": "把不同模态的特征映射到共享空间, 使语义相同的样本彼此接近。",
    "原型网络 Prototypical Networks": "用类内支持样本特征的均值作为类原型, 按到原型的距离分类。",
    "数据增强": "合成额外训练样本以缓解数据稀缺。小样本场景下分为生成式增强与传统变换增强。",
    "图神经网络 GNN": "在图的拓扑结构上做消息传递的神经网络, 用于节点/图级别任务。",
    "双曲空间 Hyperbolic Space": "负曲率空间, 容量随半径指数增长, 天然适合表达层级结构。",
    "扩散模型 Diffusion": "通过逐步去噪从高斯噪声生成数据, 也可用于样本增广。",
    "神经常微分方程 NODE": "把网络的层间变换视为连续时间动力学, 用 ODE 求解器前向传播。",
    "物理推理": "让模型理解重力、支撑、碰撞等基本物理规律, 并泛化到未见场景。",
    "主动学习 Active Learning": "模型主动挑选最有信息量的未标注样本请求标注, 以最少标注换最大收益。",
    "神经元内部表示": "利用模型内部(神经元激活、注意力、梯度)而非输出层信号来评估样本价值。",
    "样本选择": "从候选池中挑出对当前任务最有帮助的样本(演示或训练样本)。",
    "组合泛化 Compositional Generalization": "把已学概念重新组合以应对未见过的组合, 是概念级小样本的核心能力。",
    "持续学习": "按任务序列依次学习且不遗忘旧任务, 核心矛盾是稳定性与可塑性。",
    "赫布学习 Hebbian Learning": "\"一起激发的神经元连接增强\", 一种无需反向传播的局部学习规则。",
    "Vision Transformer": "把图像切块后按 Transformer 处理的架构, 是当前视觉主干预设。",
    "测试时适应 TTA": "在推理阶段用测试样本本身做无监督适配, 缓解分布偏移。",
    "半监督学习": "少量标注 + 大量未标注数据联合训练。",
    "视觉语言模型 VLM": "联合建模图像与文本的模型, 常用 CLIP 式对比预训练。",
    "个性化模型": "为每个个体单独适配的模型, 天然面临单个体样本极少的小样本问题。",
    "医疗健康": "小样本学习的高价值落地领域: 标注昂贵、隐私受限、罕见病例样本少。",
    "联邦学习 Federated Learning": "数据不出本地, 只交换模型更新的分布式训练范式。",
    "对比学习 Contrastive Learning": "通过拉近正样本对、推远负样本对来学习判别性表示。",
    "软件工程": "把 NLP 方法用于代码/缺陷报告等软件制品的领域。",
    "音频表征": "对语音/环境声提取的可判别特征, 常需应对录音条件差异。",
    "分布外泛化 OOD": "模型在训练分布之外的数据上保持性能的能力。",
    "强化微调 RFT": "用强化学习目标(奖励函数)而非监督损失来微调模型。",
    "点云表征": "对三维点集提取的特征表示, 需处理无序性与旋转不变性。",
    "骨架动作识别": "基于人体关键点序列的动作分类任务。",
    "机器人操作": "机械臂/移动机器人的抓取与操作任务。",
    "自动驾驶": "车辆感知与决策任务, 长尾场景数据极度稀缺。",
    "信息论": "用熵、互信息、率失真等工具刻画学习问题的信息极限。",
    "循环神经网络 RNN": "按时间步递归处理序列的网络结构。",
    "泛化理论": "刻画模型在未见数据上误差上界的理论工具。",
    "贝叶斯推断": "用先验与似然更新后验, 对不确定性做原则性建模。",
    "演示选择": "为上下文学习挑选放入提示的示例子集。",
    "元学习": "\"学会学习\": 从大量任务中学习如何快速适应新任务。",
    "提示调优 Prompt Tuning": "优化连续提示向量而非模型权重来适配任务。",
    "公平性": "模型在不同群体上的性能不应存在系统性差异。",
    "后门攻击": "在训练数据/流程中植入触发器, 使模型对特定输入产生攻击者期望的输出。",
    "AI 安全": "模型在对抗条件下的可靠性与鲁棒性。",
}


def parse_table(lines):
    """解析 3.6 节表 1 -> {n: {...}}"""
    out = {}
    for ln in lines:
        m = re.match(r"^\|\s*\[(\d+)\]\s*\|(.+)\|\s*$", ln.strip())
        if not m:
            continue
        n = int(m.group(1))
        cells = [c.strip() for c in m.group(2).split("|")]
        if len(cells) < 5:
            continue
        out[n] = {
            "title": cells[0], "year": cells[1], "venue": cells[2],
            "family": cells[3], "method": cells[4],
            "finding": cells[5] if len(cells) > 5 else "",
        }
    return out


def parse_refs(lines):
    """解析参考文献 -> {n: {authors, arxiv, year}}"""
    out = {}
    for ln in lines:
        m = re.match(r"^\[(\d+)\]\s+(.+)$", ln.strip())
        if not m:
            continue
        n = int(m.group(1))
        body = m.group(2)
        mm = re.match(r"^(.+?)\[J\]\.(.+)$", body)
        if not mm:
            continue
        left, right = mm.group(1), mm.group(2)
        if "." in left:
            authors_str, title = left.rsplit(".", 1)
        else:
            authors_str, title = left, ""
        authors = [a.strip() for a in authors_str.split(",") if a.strip()]
        arxiv = re.search(r"arXiv:(\d{4}\.\d{4,5})", right)
        year = re.search(r"(\d{4})\s*\.?\s*$", right.strip())
        out[n] = {
            "authors": authors,
            "ref_title": title.strip(),
            "arxiv": arxiv.group(1) if arxiv else "",
            "year": year.group(1) if year else "",
        }
    return out


def parse_body(lines):
    """
    解析正文 -> {n: {"path","heading","paras","formulas","supp"}}
    第 3-5 章段落进 paras; 第 6 章(挑战与展望)的提及进 supp 兜底。
    段落归属规则: 段落中出现的第一个论文编号 = 该段落的主体论文。
    """
    out = {}
    h2 = h3 = h4 = ""
    i = 0
    in_scope = False
    is_supp = False
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()

        if s.startswith("## "):
            h2 = s[3:].strip()
            h3 = h4 = ""
            in_scope = bool(re.match(r"^[3456]\s", h2))
            is_supp = bool(re.match(r"^6\s", h2))
            i += 1
            continue
        if s.startswith("### "):
            h3 = s[4:].strip(); h4 = ""; i += 1; continue
        if s.startswith("#### "):
            h4 = s[5:].strip(); i += 1; continue

        if not in_scope or not s or s.startswith("|") or s.startswith("---"):
            i += 1
            continue

        # 公式块
        if s.startswith("$$"):
            block = [ln]
            j = i + 1
            while j < len(lines) and "$$" not in lines[j]:
                block.append(lines[j]); j += 1
            if j < len(lines):
                block.append(lines[j])
            # 挂到最近归属的论文
            if out:
                last = max(out.keys(), key=lambda k: out[k]["_seq"])
                out[last]["formulas"].append("\n".join(b.strip() for b in block))
            i = j + 1
            continue

        # 普通段落
        para_lines = [ln]
        j = i + 1
        while j < len(lines) and lines[j].strip() and not lines[j].strip().startswith(("#", "$$", "|", "---")):
            para_lines.append(lines[j]); j += 1
        para = " ".join(x.strip() for x in para_lines)

        refs = re.findall(r"\[(\d+)\]", para)
        if refs:
            n = int(refs[0])
            if n not in out:
                out[n] = {"path": " / ".join(x for x in (h2, h3, h4) if x),
                          "heading": h4 or h3 or h2,
                          "paras": [], "formulas": [], "supp": [], "_seq": 0}
            if not out[n]["path"]:
                out[n]["path"] = " / ".join(x for x in (h2, h3, h4) if x)
                out[n]["heading"] = h4 or h3 or h2
            if is_supp:
                out[n]["supp"].append(para)
            else:
                if not out[n]["paras"]:
                    out[n]["heading"] = h4 or h3 or h2
                out[n]["paras"].append(para)
            out[n]["_seq"] = i
        i = j

    for v in out.values():
        v.pop("_seq", None)
        if not v["paras"] and v["supp"]:
            v["paras"] = v["supp"]
            v["supp"] = []
    return out


def safe_name(s):
    s = re.sub(r'[\\/:*?"<>|]', " ", s)
    return re.sub(r"\s+", " ", s).strip()


def q(s):
    """YAML 安全的双引号字符串"""
    return json.dumps(s, ensure_ascii=False)


def build():
    text = REPORT.read_text(encoding="utf-8")
    lines = text.splitlines()

    table = parse_table(lines)
    refs = parse_refs(lines)
    body = parse_body(lines)

    print(f"表1: {len(table)} 篇 | 参考文献: {len(refs)} 篇 | 正文抽取: {len(body)} 篇")

    papers_dir = VAULT / "10 Papers"
    # 清理旧卡片
    for f in papers_dir.glob("*.md"):
        f.unlink()

    fam_members = {}
    for n, t in table.items():
        fam_members.setdefault(t["family"], []).append(n)

    manifest = []
    for n in sorted(table):
        t = table[n]
        r = refs.get(n, {})
        b = body.get(n, {"path": "", "heading": "", "paras": [], "formulas": [], "supp": []})
        fam = t["family"]
        fam_node = METHOD_NODE.get(fam, fam)
        concepts = PAPER_CONCEPTS.get(n, [])
        domain = PAPER_DOMAIN.get(n)

        title = t["title"]
        authors = r.get("authors", [])
        arxiv = r.get("arxiv", "")
        year = t["year"]

        fname = safe_name(f"{n:02d} {SHORT.get(n, title[:40])}") + ".md"

        fm = [
            "---",
            "type: paper",
            f"title: {q(title)}",
            f"short: {q(SHORT.get(n, ''))}",
            "authors: [" + ", ".join(q(a) for a in authors) + "]",
            f"year: {year}",
            "venue: arXiv",
            f"arxiv: {q(arxiv)}",
            "doi: \"\"",
            "status: preprint",
            f"method_family: {q(fam)}",
            "application: [" + (q(domain) if domain else "") + "]",
            f"tags: [paper, method/{fam.lower()}]",
            f"key_finding: {q(t['finding'])}",
            "created: 2026-11-28",
            "---",
            "",
            f"# {title}",
            "",
            "> [!abstract] 一句话结论",
            f"> {t['finding']}",
            "",
            "## 元信息",
            "",
            "| 项 | 内容 |",
            "| :--- | :--- |",
            f"| 作者 | {', '.join(authors) if authors else '—'} |",
            f"| 出处 | {t['venue']} / arXiv:{arxiv} / {year} |",
            f"| 技术路线 | [[{fam_node}]] |",
            f"| 应用领域 | {'[[' + domain + ']]' if domain else '—'} |",
            f"| 报告位置 | {b['path'] or '—'} |",
            "",
            "## 方法要点",
            "",
            f"**核心方法**：{t['method']}",
            "",
        ]
        for p in b["paras"]:
            fm.append(p)
            fm.append("")

        if b["formulas"]:
            fm.append("## 关键公式")
            fm.append("")
            for f_ in b["formulas"]:
                fm.append(f_)
                fm.append("")

        fm += [
            "## 我的笔记",
            "",
            "> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。",
            "",
            "## 关联",
            "",
            f"- 技术路线：[[{fam_node}]]",
        ]
        if concepts:
            fm.append("- 概念：" + " ".join(f"[[{c}]]" for c in concepts))
        if domain:
            fm.append(f"- 领域：[[{domain}]]")
        siblings = [m for m in fam_members.get(fam, []) if m != n]
        if siblings:
            fm.append("- 同路线：" + " ".join(f"[[{m:02d} {SHORT.get(m, '')}]]" for m in siblings))
        if b["supp"]:
            fm += ["## 报告中的其他提及", ""]
            for p in b["supp"]:
                fm.append(f"- {p}")
            fm.append("")

        fm += [
            "",
            "## 溯源",
            "",
            f"源报告：[[2024-2026 小样本学习调研报告#{b['heading']}]]" if b["heading"]
            else "源报告：（报告正文无对应小节）",
            "",
        ]

        (papers_dir / fname).write_text("\n".join(fm), encoding="utf-8")
        manifest.append({"n": n, "file": fname, "title": title, "short": SHORT.get(n, ""),
                         "family": fam, "domain": domain, "arxiv": arxiv, "year": year,
                         "finding": t["finding"], "method": t["method"]})

    # ---- 方法节点 ----
    mdir = VAULT / "20 Methods"
    for f in mdir.glob("*.md"):
        f.unlink()
    for fam, node in METHOD_NODE.items():
        members = sorted(fam_members.get(fam, []))
        lines_out = [
            "---", "type: method", f"title: {q(node)}", f"family: {q(fam)}",
            f"count: {len(members)}", "tags: [method]", "created: 2026-11-28", "---", "",
            f"# {node}", "",
            "> [!info] 路线定义",
            f"> {METHOD_BLURB.get(fam, '')}", "",
            f"## 本路线论文（{len(members)} 篇）", "",
        ]
        for m in members:
            t = table[m]
            lines_out.append(f"- [[{m:02d} {SHORT.get(m, '')}]] — {t['title']}")
            lines_out.append(f"  - {t['finding']}")
        lines_out += ["", "## 路线特征", "", "- 优势：", "- 局限：", "", "## 与其他路线的关系", ""]
        (mdir / f"{safe_name(node)}.md").write_text("\n".join(lines_out), encoding="utf-8")

    # ---- 领域节点 ----
    ddir = VAULT / "40 Domains"
    for f in ddir.glob("*.md"):
        f.unlink()
    dom_members = {}
    for n, d in PAPER_DOMAIN.items():
        dom_members.setdefault(d, []).append(n)
    for d, members in dom_members.items():
        members.sort()
        out = [
            "---", "type: domain", f"title: {q(d)}", f"count: {len(members)}",
            "tags: [domain]", "created: 2026-11-28", "---", "",
            f"# {d}", "",
            "## 该领域的小样本论文", "",
        ]
        for m in members:
            out.append(f"- [[{m:02d} {SHORT.get(m, '')}]] — {table[m]['method']}")
        out += ["", "## 领域特有问题", "", "- 数据为什么稀缺：", "- 标注约束：", "- 评价指标特殊性：", ""]
        (ddir / f"{safe_name(d)}.md").write_text("\n".join(out), encoding="utf-8")

    # ---- 概念节点 ----
    cdir = VAULT / "30 Concepts"
    for f in cdir.glob("*.md"):
        f.unlink()
    concept_papers = {}
    for n, cs in PAPER_CONCEPTS.items():
        for c in cs:
            concept_papers.setdefault(c, []).append(n)
    for c in sorted(concept_papers):
        members = sorted(concept_papers[c])
        out = [
            "---", "type: concept", f"title: {q(c)}", f"count: {len(members)}",
            "tags: [concept]", "created: 2026-11-28", "---", "",
            f"# {c}", "",
            "> [!info] 定义",
            f"> {CONCEPT_DEF.get(c, '（待补充）')}", "",
            f"## 相关论文（{len(members)} 篇）", "",
        ]
        for m in members:
            out.append(f"- [[{m:02d} {SHORT.get(m, '')}]] — {table[m]['method']}")
        out += ["", "## 我的理解", "", "", "## 相近概念辨析", ""]
        (cdir / f"{safe_name(c)}.md").write_text("\n".join(out), encoding="utf-8")

    # ---- 源文档副本 ----
    sdir = VAULT / "90 Sources"
    shutil.copy2(REPORT, sdir / "2024-2026 小样本学习调研报告.md")

    # ---- 首页 dashboard ----
    fam_count = {f: len(v) for f, v in fam_members.items()}
    home = [
        "---",
        "type: dashboard",
        "title: 小样本学习知识库",
        "tags: [dashboard]",
        "---",
        "",
        "# 小样本学习知识库",
        "",
        f"> [!info] 规模",
        f"> **{len(table)} 篇** 2024–2026 年小样本学习预印本 · **{len(METHOD_NODE)} 条** 技术路线 "
        f"· **{len(concept_papers)} 个** 概念 · **{len(dom_members)} 个** 应用领域",
        ">",
        "> 数据来源：[[2024-2026 小样本学习调研报告]]（全部卡片内容摘自该报告，未作推断性补充）",
        "",
        "## 按技术路线进入",
        "",
        "| 路线 | 篇数 | 一句话 |",
        "| :--- | :-- | :--- |",
    ]
    for fam, node in METHOD_NODE.items():
        home.append(f"| [[{node}]] | {fam_count.get(fam, 0)} | {METHOD_BLURB.get(fam, '').split('。')[0]} |")

    home += ["", "## 全部论文", "",
             "| # | 论文 | 年 | 路线 | 核心结论 |",
             "| :-- | :--- | :-- | :--- | :--- |"]
    for n in sorted(table):
        t = table[n]
        home.append(f"| {n} | [[{n:02d} {SHORT.get(n, '')}]] | {t['year']} | "
                    f"{t['family'].replace('-based', '')} | {t['finding']} |")

    home += ["", "## 按应用领域", ""]
    for d, members in sorted(dom_members.items()):
        home.append(f"- [[{d}]] — " + "、".join(f"[[{m:02d} {SHORT.get(m, '')}]]" for m in sorted(members)))

    home += ["", "## 概念索引", ""]
    for c in sorted(concept_papers):
        home.append(f"- [[{c}]] ({len(concept_papers[c])})")

    home += [
        "", "## 怎么用这个库", "",
        "1. **找论文**：`Ctrl+O` 快速跳转，或左侧搜索（全文检索支持中文任意子串）",
        "2. **看关系**：打开左侧「关系图谱」，蓝色=论文、紫色=方法、橙色=概念、绿色=领域",
        "3. **写笔记**：新笔记放 `50 Notes/`，用双链语法连到论文或概念，自动进入图谱",
        "4. **加论文**：把 PDF 放进 `_attachments/`，用 `_templates/论文卡片.md` 建卡片，再跑一次索引",
        "5. **命令行检索**：`python tools/kb_search.py \"你的问题\"`，加 `--json` 给 AI 用",
        "",
        "## 待补充", "",
        "- [ ] 为每篇论文补充「代码仓库」链接",
        "- [ ] 补充正式发表版本（会议/期刊）的录用信息",
        "- [ ] 把 `50 Notes/` 里的阅读笔记与论文卡片互链",
        "",
    ]
    (VAULT / "🏠 首页.md").write_text("\n".join(home), encoding="utf-8")

    # ---- manifest 供索引与首页使用 ----
    (ROOT / "kb_data").mkdir(exist_ok=True)
    (ROOT / "kb_data" / "papers.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"论文卡片 {len(manifest)} 张 | 方法节点 {len(METHOD_NODE)} | "
          f"领域节点 {len(dom_members)} | 概念节点 {len(concept_papers)}")
    return manifest


if __name__ == "__main__":
    import sys
    if "--force" not in sys.argv:
        print("build_cards.py 是旧生成器：它会删除 30 Concepts / 40 Domains 下所有笔记，并整份覆盖首页，"
              "同时论文卡片内容仍取自未核验的调研报告。\n"
              "现在请用：tools/build_indexes.py + tools/build_route_pages.py + tools/domain_pages.py。\n"
              "确实要从报告重建，再加 --force。")
        sys.exit(1)
    build()
