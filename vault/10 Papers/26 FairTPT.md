---
type: paper
title: "Fairness-Aware Test-Time Prompt Tuning"
short: "FairTPT"
authors: ["Yoann Launay", "Parameswaran Kamalaruban", "Tom Kempton", "Stuart Burrell", "David Sutton"]
year: 2026
venue: arXiv
arxiv: "2608.25707"
doi: ""
status: preprint
method_family: "Model-based"
application: []
tags: [paper, method/model-based]
cssclasses: [paper-card]
key_finding: "优于所有事件级测试时去偏方法"
source_file: "科研/调研报告论文/2608.25707.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "最小化目标边际熵、最大化虚假边际熵"
---
# Fairness-Aware Test-Time Prompt Tuning

> [!abstract] 一句话结论
> 优于所有事件级测试时去偏方法

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Yoann Launay / Parameswaran Kamalaruban / Tom Kempton / Stuart Burrell / David Sutton |
| 出处 | arXiv · arXiv:2608.25707 · 2026 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | — |
| 报告位置 | 5 理论框架与方法论创新 / 5.3 公平感知的测试时提示调优 / 5.3.1 FairTPT方法的设计原则 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2608.25707.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2608.25707.pdf#height=850]]

## 方法要点

**核心方法**：最小化目标边际熵、最大化虚假边际熵

Yoann Launay等人提出了FairTPT，一种公平感知的episodic测试时提示调优方法[26]。该方法通过联合最小化目标边际熵并最大化虚假边际熵，有效解决了预训练模型在分布偏移下的系统性偏见问题。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathcal{H}(Y|\hat Y)$ 与 $\mathcal{H}(A|\hat Y)$ | 准 + 公平两个熵 | [[ƒ03 损失函数#F-15 熵\|F-15]] |
> | 2 | $\mathcal{L}=\mathcal{H}(Y|\hat Y)-\lambda\mathcal{H}(A|\hat Y)$ | 最大化属性熵 = 去偏 | [[ƒ03 损失函数#F-15 熵\|F-15]] |

### 1. 问题

测试时提示调优（TPT）在分布偏移下会放大预训练模型的系统性偏见：模型对敏感属性 $A$（如性别、肤色）的预测与真实分布不符。

### 2. 两个熵

目标边际熵（越小越确定）：

$$
\mathcal{H}(Y\mid\hat Y)=-\sum_y \hat p(y)\log \hat p(y)
$$

虚假边际熵（越大越好，即预测与敏感属性尽量独立）：

$$
\mathcal{H}(A\mid\hat Y)=-\sum_a \hat p(a)\log \hat p(a)
$$

### 3. 损失

$$
\mathcal{L}=\mathcal{H}(Y\mid\hat Y)-\lambda\,\mathcal{H}(A\mid\hat Y)
$$

（卡片式 20）第一项让预测自信，第二项让"预测类别"与"敏感属性"的边缘分布尽量均匀——若 $\hat Y$ 与 $A$ 独立，则给定 $\hat Y$ 后 $A$ 的分布应接近先验，熵最大。

### 4. 为什么最大化 $\mathcal{H}(A\mid\hat Y)$ 能去偏

$$
\mathcal{H}(A\mid \hat Y)=\mathcal{H}(A)-\mathcal{H}(A;\hat Y)
$$

（在 $\hat Y$ 离散、$A$ 离散时，条件熵与互信息的关系为 $I(A;\hat Y)=\mathcal{H}(A)-\mathcal{H}(A\mid\hat Y)$。）所以最大化 $\mathcal{H}(A\mid\hat Y)$ 等价于**最小化 $I(A;\hat Y)$**，即压掉预测中关于敏感属性的信息。这与"公平性 = 预测与敏感属性独立"的定义直接对应。

### 5. episodic 形式

TPT 的做法是对同一测试样本做多次增强，得到一簇预测，用一致性 + 熵做优化。FairTPT 在这之上加去偏项，按 episode 组织。

> [!warning] 推导的边界
> ① 最大化 $\mathcal{H}(A\mid\hat Y)$ 同时也会压低 $\mathcal{H}(\hat Y)$ 的某些方向，可能与准确率冲突，$\lambda$ 即折中；② 需要 $A$ 的标签（至少测试时可推断），否则无法算 $\mathcal{H}(A\mid\hat Y)$；③ 卡片所写"最大化虚假边际熵"与 $I(A;\hat Y)$ 最小化等价，但若 $A$ 连续则需换成相关/距离度量。
>
> 证据：式 (20) 与"联合最小化目标边际熵、最大化虚假边际熵"取自卡片〔原文〕；互信息恒等式为通用结论〔通用形式〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 概念：[[测试时适应 TTA]] [[提示调优 Prompt Tuning]] [[公平性]]
- 同路线：[[02 FewMMBench]] [[03 FLARE]] [[06 VISION]] [[08 Neural Force Field]] [[09 NeuFS]] [[11 Compositional CFSL]] [[24 ICL as Bayesian]] [[25 Meta-Sel]]

## 溯源

源报告：[[2024-2026 小样本学习调研报告#5.3.1 FairTPT方法的设计原则]]
