---
type: paper
title: "Unlocking Compositional Generalization in Continual Few-Shot Learning"
short: "Compositional CFSL"
authors: ["Phu-Quy Nguyen-Lam", "Phu-Hoa Pham", "Dao Sy Duy Minh", "Chi-Nguyen Tran", "Huynh Trung Kiet", "Long Tran-Thanh"]
year: 2026
venue: arXiv
arxiv: "2605.11710"
doi: ""
status: preprint
method_family: "Model-based"
application: []
tags: [paper, method/model-based]
cssclasses: [paper-card]
key_finding: "未见概念泛化最优且遗忘最小"
source_file: "科研/调研报告论文/2605.11710.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "表示学习与组合推理解耦的双阶段策略"
---
# Unlocking Compositional Generalization in Continual Few-Shot Learning

> [!abstract] 一句话结论
> 未见概念泛化最优且遗忘最小

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Phu-Quy Nguyen-Lam / Phu-Hoa Pham / Dao Sy Duy Minh / Chi-Nguyen Tran / Huynh Trung Kiet / Long Tran-Thanh |
| 出处 | arXiv · arXiv:2605.11710 · 2026 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | — |
| 报告位置 | 3 核心技术演进分析 / 3.5 持续学习与测试时适应 / 3.5.1 解耦表示学习与组合推理 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2605.11710.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2605.11710.pdf#height=850]]

## 方法要点

**核心方法**：表示学习与组合推理解耦的双阶段策略

在持续小样本学习中，Phu-Quy Nguyen-Lam等人指出了表示学习与组合推理之间的结构性冲突[11]。他们提出了解耦范式，通过在训练期间优化整体类别身份以保持可泛化的对象级几何结构，并在推理期间动态组合保留的槽位。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 3 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathcal{L}_{\text{cls}}=-\sum\log p$ | 第一阶段分类 | [[ƒ03 损失函数#F-14 交叉熵（分类的默认损失）\|F-14]] |
> | 2 | $\Vert\mathbf{U}^\top\mathbf{U}-\mathbf{I}\Vert_F^2$ | 槽位正交约束 | [[ƒ03 损失函数#F-20 L2 正则 / 权重衰减\|F-20]] |
> | 3 | InfoNCE | 第二阶段对比 | [[ƒ03 损失函数#F-19 InfoNCE / 监督对比\|F-19]] |

### 1. 问题

持续小样本学习（CFSL）：任务序列到来，要学新概念又不能忘旧的。该文指出**表示学习与组合推理存在结构性冲突**——为了分类整体类别而学的表示，会把"可复用的部件"揉碎。

### 2. 双阶段解耦

**训练期**：只优化整体类别身份，保持对象级几何结构：

$$
\mathcal{L}_{\text{cls}}=-\sum_i\log p\big(y_i\mid f_\phi(x_i)\big)
$$

**推理期**：把保留的"槽位"（slot）动态组合成新概念：

$$
\hat y=\arg\max_{c}\;\big\langle \mathbf{z},\ \textstyle\sum_{k\in\mathcal{C}_c}\mathbf{u}_k\big\rangle
$$

$\mathbf{u}_k$ 为第 $k$ 个槽位向量，$\mathcal{C}_c$ 为概念 $c$ 的部件组合。

### 3. 槽位正则

$$
\mathcal{L}=\mathcal{L}_{\text{cls}}+\lambda\,\mathcal{L}_{\text{slot}}
$$

（卡片式 9）$\mathcal{L}_{\text{slot}}$ 的作用是让槽位**互相解耦**（不同槽位编码不同部件），常用正交/稀疏约束：

$$
\mathcal{L}_{\text{slot}}=\big\|\mathbf{U}^\top\mathbf{U}-\mathbf{I}\big\|_F^2
$$

### 4. 为什么解耦能减遗忘

若表示 $f_\phi$ 只编码"整体类别"，新任务到来时梯度会改写整个表示，旧类的几何结构被破坏 → 遗忘。若部件槽位被显式约束为解耦且共享，新概念只是槽位的新组合，不需要改写已有槽位 → 遗忘最小。这解释了卡片"未见概念泛化最优且遗忘最小"的结论〔原文〕。

> [!warning] 推导的边界
> ① 槽位数量需预设，且要有"部件"的监督或强先验，否则学不出语义对应；② 正交约束在槽位数多于特征维度时不可行；③ 上述为按"解耦范式 + 动态组合槽位"描述重建〔推断〕，式 (9) 取自卡片。
>
> 证据：式 (9) 与"训练期优化整体身份、推理期动态组合槽位、遗忘最小"取自卡片〔原文〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 概念：[[组合泛化 Compositional Generalization]] [[持续学习]]
- 同路线：[[02 FewMMBench]] [[03 FLARE]] [[06 VISION]] [[08 Neural Force Field]] [[09 NeuFS]] [[24 ICL as Bayesian]] [[25 Meta-Sel]] [[26 FairTPT]]
## 报告中的其他提及

- Phu-Quy Nguyen-Lam等人提出的解耦范式展示了提升组合泛化能力的潜力[11]。未来研究可以进一步探索如何在表示学习阶段保持概念的可组合性，以及在推理阶段如何高效地组合已知概念来泛化到新任务。这一方向对于实现真正的少样本概念学习具有重要意义。


## 溯源

源报告：[[2024-2026 小样本学习调研报告#3.5.1 解耦表示学习与组合推理]]
