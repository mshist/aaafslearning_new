---
type: paper
title: "Federated Few-Shot Learning for Epileptic Seizure Detection Under Privacy Constraints"
short: "Federated Seizure"
authors: ["Ekaterina Sysoykova", "Bernhard Anzengruber-Tanase", "Michael Haslgrubler", "Philipp Seidl", "Alois Ferscha"]
year: 2025
venue: arXiv
arxiv: "2512.13717"
doi: ""
status: preprint
method_family: "Optimization-based"
application: ["医疗健康"]
tags: [paper, method/optimization-based]
cssclasses: [paper-card]
key_finding: "各站点平均平衡准确率0.77"
source_file: "科研/调研报告论文/2512.13717.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "两阶段联邦小样本学习"
---
# Federated Few-Shot Learning for Epileptic Seizure Detection Under Privacy Constraints

> [!abstract] 一句话结论
> 各站点平均平衡准确率0.77

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Ekaterina Sysoykova / Bernhard Anzengruber-Tanase / Michael Haslgrubler / Philipp Seidl / Alois Ferscha |
| 出处 | arXiv · arXiv:2512.13717 · 2025 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | [[医疗健康（领域）]] |
| 报告位置 | 4 跨领域应用进展 / 4.1 医疗健康领域的应用 / 4.1.2 隐私保护下的癫痫检测 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2512.13717.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2512.13717.pdf#height=850]]

## 方法要点

**核心方法**：两阶段联邦小样本学习

Ekaterina Sysoykova等人提出了联邦小样本学习框架[16]。该框架用于在隐私约束下进行癫痫发作检测，通过两阶段训练实现了跨机构的知识共享与患者个性化适配。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\theta_{\text{global}}=\sum\frac{n_k}{n}\theta_k$ | 联邦加权平均 | [[ƒ04 原型与类表示#F-23 均值原型，以及它为什么能降噪\|F-23]] |
> | 2 | $\mathrm{BA}=\frac12(\frac{TP}{TP+FN}+\frac{TN}{TN+FP})$ | 不平衡下的指标 | [[ƒ10 指标与选择#F-61 准确率与平衡准确率\|F-61]] |

### 1. 设定

$K$ 个机构（站点），数据不出域。每站点数据量 $n_k$、分布不同（患者群体、设备差异）。任务是癫痫发作检测，各站正样本都少。

### 2. 第一阶段：联邦聚合共享表示

$$
\theta_{\text{global}}=\sum_{k=1}^{K}\frac{n_k}{n}\theta_k,\qquad n=\sum_k n_k
$$

（卡片式 14）即 FedAvg：按样本量加权平均各站参数。这一步只学"共性"。

### 3. 第二阶段：站点级个性化

以 $\theta_{\text{global}}$ 为初始化，各站本地做少样本适应：

$$
\theta_k^\star=\theta_{\text{global}}-\alpha\nabla_\theta\mathcal{L}_k\big(\mathcal{D}_k^{\text{few}}\big)
$$

这就是把联邦学习当"元学习的外层"、把本地适应当"内层"——所以叫"联邦小样本"。

### 4. 为什么两阶段

单阶段联邦平均会把各站的差异平均掉（数据非独立同分布时收敛慢且精度差）；单阶段本地训练又缺共享知识。两阶段的分解是

$$
\underbrace{\theta_{\text{global}}}_{\text{可迁移的共性}}+\underbrace{\Delta\theta_k}_{\text{站点特异性}}
$$

$\Delta\theta_k$ 只需少量本地数据估计，参数少、方差小。

### 5. 评价

用平衡准确率（balanced accuracy）而非普通准确率，因为发作段远少于非发作段：

$$
\text{BA}=\frac{1}{2}\Big(\frac{TP}{TP+FN}+\frac{TN}{TN+FP}\Big)
$$

> [!warning] 推导的边界
> ① FedAvg 在非独立同分布下不保证收敛到全局最优；② 个性化步长 $\alpha$ 与本地样本量需匹配，样本极少时一步就过拟合；③ 隐私保证只在"梯度/参数不出域"层面，模型反演攻击仍可能泄露。
>
> 证据：式 (14) 与"两阶段联邦小样本、BA 0.77"取自卡片〔原文〕；个性化作为 MAML 式内层的解释为推导〔推断〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 概念：[[联邦学习 Federated Learning]] [[医疗健康（领域）]]
- 领域：[[医疗健康（领域）]]
- 同路线：[[10 ACSESS]] [[12 Hebbian Memory Routing]] [[14 SWIFT]] [[15 Pain Assessment]] [[19 PointRFT]] [[23 Less is More]]
## 报告中的其他提及

- 在医疗、金融等隐私敏感领域，联邦小样本学习将发挥关键作用[16]。未来研究需要探索更高效的联邦聚合机制，以及如何在保护隐私的同时实现跨机构知识的高效迁移。差分隐私、安全多方计算等技术与小样本学习的结合，将是一个富有前景的研究方向。


## 溯源

源报告：[[2024-2026 小样本学习调研报告#4.1.2 隐私保护下的癫痫检测]]
