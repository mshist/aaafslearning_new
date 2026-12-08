---
type: paper
title: "Meta-Sel: Efficient Demonstration Selection for In-Context Learning via Supervised Meta-Learning"
short: "Meta-Sel"
authors: ["Xubin Wang", "Weijia Jia"]
year: 2026
venue: arXiv
arxiv: "2602.12123"
doi: ""
status: preprint
method_family: "Model-based"
application: []
tags: [paper, method/model-based]
cssclasses: [paper-card]
key_finding: "在12种方法基准中位居前列，无需模型微调"
source_file: "科研/调研报告论文/2602.12123.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "监督元学习评分函数选择演示"
---
# Meta-Sel: Efficient Demonstration Selection for In-Context Learning via Supervised Meta-Learning

> [!abstract] 一句话结论
> 在12种方法基准中位居前列，无需模型微调

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Xubin Wang / Weijia Jia |
| 出处 | arXiv · arXiv:2602.12123 · 2026 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | — |
| 报告位置 | 5 理论框架与方法论创新 / 5.2 演示选择的元学习框架 / 5.2.1 Meta-Sel框架的设计与实现 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2602.12123.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2602.12123.pdf#height=850]]

## 方法要点

**核心方法**：监督元学习评分函数选择演示

Xubin Wang等人提出了Meta-Sel框架[25]，通过监督元学习构建轻量级的演示选择评分函数。该方法利用TF-IDF余弦相似度和长度兼容性比率作为元特征，在不进行模型微调、不进行在线探索、不增加额外LLM调用的情况下实现了高效的少样本演示选择。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $s_\phi(d)=g_\phi(\phi_1,\phi_2)$ | 学习型选择打分 | [[ƒ10 指标与选择#F-63 主动学习的不确定性度量\|F-63]] |
> | 2 | $\phi_1=\cos(\mathrm{tfidf}(d),\mathrm{tfidf}(q))$ | 文本相似度特征 | [[ƒ01 距离与相似度#F-02 L2 归一化 + 余弦相似度\|F-02]] |

### 1. 设定

演示选择（demonstration selection）：给 LLM 挑哪些示例放进上下文。已有方法要么需要调模型、要么需要在线试错。

### 2. 元特征

对候选演示 $d$ 与查询 $q$，构造两个特征：

$$
\phi_1(d,q)=\cos\big(\mathrm{tfidf}(d),\mathrm{tfidf}(q)\big),\qquad
\phi_2(d,q)=\frac{\min(|d|,|q|)}{\max(|d|,|q|)}
$$

前者是语义相似度，后者是长度兼容比（避免示例过长挤占上下文）。

### 3. 评分函数

$$
s_\phi(d)=g_\phi\big(\phi_1(d,q),\phi_2(d,q)\big)
$$

$g_\phi$ 是轻量模型（线性/小 MLP），$\phi$ 由**监督元学习**得到：在多个"任务 + 已知最优演示集"上训练，学"什么样的示例对该查询有用"。

### 4. 选择规则

$$
\mathcal{D}^*=\{d\in\mathcal{C}:s_\phi(d)>\tau\}
$$

（卡片式 19）阈值 $\tau$ 控制选入数量；也可改成 top-$k$。

### 5. 为什么不用 LLM 也能选好

关键假设：**演示的有用性主要由"与查询的相似度 + 长度兼容"决定**，而非需要 LLM 深层理解。若该假设成立，则 $s_\phi$ 可用极低成本近似"LLM 视角下的有用性"。代价是假设不成立时（如需要推理链匹配的任务）会失效。

### 6. 元学习的角色

$\phi$ 在任务分布上学，使 $g_\phi$ 学到的不是"通用相似度"而是"对本类任务有效的相似度"。这与度量学习同构：学一个任务分布下的度量，只是输入是文本统计特征而非嵌入。

> [!warning] 推导的边界
> ① TF-IDF 是词袋统计，对语义改写不敏感；② 长度比只处理"挤占"，不处理"信息量"；③ 上述两特征为卡片明确列出的元特征〔原文〕，但 $g_\phi$ 的具体形式与训练数据构造须核对。
>
> 证据："TF-IDF 余弦 + 长度兼容比作元特征、监督元学习评分函数、无需微调/在线探索"取自要点〔原文〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 概念：[[上下文学习 ICL]] [[演示选择]] [[元学习]]
- 同路线：[[02 FewMMBench]] [[03 FLARE]] [[06 VISION]] [[08 Neural Force Field]] [[09 NeuFS]] [[11 Compositional CFSL]] [[24 ICL as Bayesian]] [[26 FairTPT]]

## 溯源

源报告：[[2024-2026 小样本学习调研报告#5.2.1 Meta-Sel框架的设计与实现]]
