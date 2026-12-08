---
type: paper
title: "Automatic Combination of Sample Selection Strategies for Few-Shot Learning"
short: "ACSESS"
authors: ["Branislav Pecher", "Ivan Srba", "Maria Bielikova", "Joaquin Vanschoren"]
year: 2024
venue: arXiv
arxiv: "2402.03038"
doi: ""
status: preprint
method_family: "Optimization-based"
application: []
tags: [paper, method/optimization-based]
cssclasses: [paper-card]
key_finding: "组合策略优于所有单一策略，少样本时收益最大"
source_file: "科研/调研报告论文/2402.03038.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "23种选择策略自动组合"
---
# Automatic Combination of Sample Selection Strategies for Few-Shot Learning

> [!abstract] 一句话结论
> 组合策略优于所有单一策略，少样本时收益最大

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Branislav Pecher / Ivan Srba / Maria Bielikova / Joaquin Vanschoren |
| 出处 | arXiv · arXiv:2402.03038 · 2024 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | — |
| 报告位置 | 3 核心技术演进分析 / 3.4 主动学习与智能样本选择 / 3.4.2 自适应策略组合 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2402.03038.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2402.03038.pdf#height=850]]

## 方法要点

**核心方法**：23种选择策略自动组合

Branislav Pecher等人提出了ACSESS方法，自动组合多种样本选择策略[10]。该方法系统考察了23种样本选择策略对5种上下文学习模型和3种小样本学习方法（元学习、小样本微调）在6个文本数据集和8个图像数据集上的影响。实验表明，这种组合策略在文本和图像数据集上均优于所有单一选择策略，并在极少量样本场景下收益最大，随着样本数量增加其优势逐渐减弱。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $s(\mathcal{D})=\sum_m w_m s_m(\mathcal{D})$ | 多打分器加权组合 | [[ƒ03 损失函数#F-21 多任务加权总损失\|F-21]] |
> | 2 | $\max_{\mathbf{w}}\mathbb{E}[\mathcal{U}(\sum w_m s_m)]$ | 学组合权重 | [[ƒ03 损失函数#F-21 多任务加权总损失\|F-21]] |

### 1. 设定

样本选择：从候选池 $\mathcal{D}$ 里挑 $k$ 个样本给模型用。已有 23 种启发式策略 $s_1,\dots,s_M$（熵、边际、长度、相似度…），问题是**该用哪个**。

### 2. 组合策略

把各策略的分数线性组合：

$$
s(\mathcal{D})=\sum_{m=1}^{M}w_m\,s_m(\mathcal{D}),\qquad w_m\ge0,\ \sum_m w_m=1
$$

按 $s$ 排序取 top-$k$。

### 3. 学权重

$$
\max_{\mathbf{w}}\;\mathbb{E}_{\mathcal{D}}\Big[\mathcal{U}\Big(\sum_{m}w_m s_m(\mathcal{D})\Big)\Big]
$$

（卡片式 8）$\mathcal{U}$ 是下游效用（验证集精度）。这是**黑箱优化**：$\mathcal{U}$ 对 $\mathbf{w}$ 不可导，所以实际用网格/随机搜索或贝叶斯优化，而不是梯度法。

### 4. 为什么组合优于单一

设各策略的排序与"真实价值"排序的相关性为 $\rho_m$，则组合排序的相关性不低于 $\max_m\rho_m$，且当各策略误差**不相关**时严格更高——这是"集成优于个体"的标准论证。代价是 $M$ 大时组合的方差也上升。

### 5. 为什么"少样本时收益最大"

$k$ 小时，单个策略的偏差被放大（选错一个就占 $1/k$ 权重）；组合能平均掉偏差。$k$ 大时偏差被稀释，组合的边际收益下降——与卡片结论一致〔原文〕。

> [!warning] 推导的边界
> ① 权重在验证集上学、在测试集上用，验证集小时 $\mathbf{w}$ 本身过拟合；② 23 种策略里有高度相关的，"不相关误差"假设不成立，实际增益小于理论；③ 效用 $\mathcal{U}$ 依赖具体下游模型，换模型要重学权重。
>
> 证据：式 (8) 与"23 种策略自动组合、少样本收益最大"取自卡片〔原文〕；集成相关性论证为通用形式〔通用形式〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 概念：[[主动学习 Active Learning]] [[样本选择]]
- 同路线：[[12 Hebbian Memory Routing]] [[14 SWIFT]] [[15 Pain Assessment]] [[16 Federated Seizure]] [[19 PointRFT]] [[23 Less is More]]

## 溯源

源报告：[[2024-2026 小样本学习调研报告#3.4.2 自适应策略组合]]
