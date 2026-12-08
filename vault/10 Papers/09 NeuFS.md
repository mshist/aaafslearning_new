---
type: paper
title: "Neuron-Aware Active Few-Shot Learning for LLMs"
short: "NeuFS"
authors: ["Zhuowei Chen", "Liwei Chen", "Christian Schunn", "Raquel Coelho", "Xiang Lorraine Li"]
year: 2026
venue: arXiv
arxiv: "2607.02423"
doi: ""
status: preprint
method_family: "Model-based"
application: []
tags: [paper, method/model-based]
cssclasses: [paper-card]
key_finding: "内部神经元激活优于外部嵌入选择信号"
source_file: "科研/调研报告论文/2607.02423.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "神经元激活表示+双准则样本选择"
---
# Neuron-Aware Active Few-Shot Learning for LLMs

> [!abstract] 一句话结论
> 内部神经元激活优于外部嵌入选择信号

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Zhuowei Chen / Liwei Chen / Christian Schunn / Raquel Coelho / Xiang Lorraine Li |
| 出处 | arXiv · arXiv:2607.02423 · 2026 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | — |
| 报告位置 | 3 核心技术演进分析 / 3.4 主动学习与智能样本选择 / 3.4.1 神经元感知的样本选择范式 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2607.02423.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2607.02423.pdf#height=850]]

## 方法要点

**核心方法**：神经元激活表示+双准则样本选择

在数据标注成本高昂的背景下，如何从海量未标记数据中选择最有价值的样本成为研究热点。传统的样本选择多依赖于输出层信号，如预测熵或置信度。Zhuowei Chen等人提出的NeuFS框架将选择范式转移到了模型内部动态[9]。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathrm{Sim}=\sum_l\cos(a^{(l)},a^{(l)})$ | 神经元级相似度 | [[ƒ01 距离与相似度#F-02 L2 归一化 + 余弦相似度\|F-02]] |
> | 2 | $\text{nov}(x)=1-\max\mathrm{Sim}$ | 新颖度（选样本） | [[ƒ10 指标与选择#F-63 主动学习的不确定性度量\|F-63]] |

### 1. 问题

样本选择（挑哪些未标注样本去标注）传统上用输出层信号：预测熵、置信度、margin。这些信号只反映"模型输出的不确定"，不反映"模型内部是否真的见过这类模式"。

### 2. 神经元级表示

取第 $l$ 层激活 $\mathbf{a}^{(l)}(x)$，跨层计算样本相似度：

$$
\mathrm{Sim}(x_i,x_j)=\sum_l\cos\big(\mathbf{a}^{(l)}(x_i),\mathbf{a}^{(l)}(x_j)\big)
$$

（卡片式 7）这是把"内部动态"当作表示，与输出层概率无关。

### 3. 双准则

**代表性**（与已有样本的覆盖关系）：

$$
\text{rep}(x)=\frac{1}{|\mathcal{L}|}\sum_{x_j\in\mathcal{L}}\mathrm{Sim}(x,x_j)
$$

**多样性/新颖性**（与已选集合的差异）：

$$
\text{nov}(x)=1-\max_{x_j\in\mathcal{Q}_{\text{sel}}}\mathrm{Sim}(x,x_j)
$$

最终分数：

$$
s(x)=\lambda\,\text{rep}(x)+(1-\lambda)\,\text{nov}(x)
$$

取 top-$b$。

### 4. 为什么内部信号更好

输出层信号是**低维投影**：不同内部模式可能在输出上表现相同（都"不确定"），无法区分。神经元激活是高维的，能分辨"不确定的原因"——是没见过的类，还是见过的类但边界模糊。前者值得标注，后者不值得。

### 5. 与少样本的关系

选择的目标是让 $K$ 个标注样本覆盖尽可能多的类内方差，从而降低原型/分类器的估计方差。这与"随机抽 $K$ 个"的差别，在类内多峰时最大。

> [!warning] 推导的边界
> ① 跨层余弦对层数/宽度敏感，需归一化；② $\lambda$ 平衡代表性与多样性，任务不同最优值不同；③ 上述双准则式为按"双准则样本选择"描述重建〔推断〕，具体准则定义须核对。
>
> 证据：式 (7) 与"内部神经元激活优于外部嵌入选择信号、双准则"取自卡片〔原文〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 概念：[[主动学习 Active Learning]] [[神经元内部表示]]
- 同路线：[[02 FewMMBench]] [[03 FLARE]] [[06 VISION]] [[08 Neural Force Field]] [[11 Compositional CFSL]] [[24 ICL as Bayesian]] [[25 Meta-Sel]] [[26 FairTPT]]
## 报告中的其他提及

- Zhuowei Chen等人的NeuFS框架开辟了基于模型内部动态进行样本选择的新方向[9]。未来研究可以进一步探索如何利用注意力权重、梯度信息、神经元激活模式等内部信号，构建更精准的样本价值评估体系。这种从输出层信号向内部动态的范式转移，有望显著提升主动学习的效率。


## 溯源

源报告：[[2024-2026 小样本学习调研报告#3.4.1 神经元感知的样本选择范式]]
