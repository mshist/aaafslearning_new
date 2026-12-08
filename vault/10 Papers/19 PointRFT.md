---
type: paper
title: "PointRFT: Explicit Reinforcement Fine-tuning for Point Cloud Few-shot Learning"
short: "PointRFT"
authors: ["Yankai Wang", "Yiding Sun", "Qirui Wang", "Pengbo Li", "Chaoyi Lu", "Dongxu Zhang"]
year: 2026
venue: arXiv
arxiv: "2603.23957"
doi: ""
status: preprint
method_family: "Optimization-based"
application: ["三维点云"]
tags: [paper, method/optimization-based]
cssclasses: [paper-card]
key_finding: "一致优于监督微调，数据稀缺下达到最优"
source_file: "科研/调研报告论文/2603.23957.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "强化微调+精度奖励与分散奖励"
---
# PointRFT: Explicit Reinforcement Fine-tuning for Point Cloud Few-shot Learning

> [!abstract] 一句话结论
> 一致优于监督微调，数据稀缺下达到最优

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Yankai Wang / Yiding Sun / Qirui Wang / Pengbo Li / Chaoyi Lu / Dongxu Zhang |
| 出处 | arXiv · arXiv:2603.23957 · 2026 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | [[三维点云]] |
| 报告位置 | 4 跨领域应用进展 / 4.3 三维感知与点云处理 / 4.3.1 点云表示学习的强化微调 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2603.23957.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2603.23957.pdf#height=850]]

## 方法要点

**核心方法**：强化微调+精度奖励与分散奖励

Yankai Wang等人提出了PointRFT方法[19]。这是首个专为点云表示学习设计的强化微调范式，通过设计专门的精度奖励和分散奖励函数，在数据稀缺场景下释放了点云基础模型的表征能力。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 3 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\nabla J=\mathbb{E}[R\nabla\log\pi]$ | 策略梯度 | [[ƒ03 损失函数#F-22 策略梯度 / PPO（用 RL 微调）\|F-22]] |
> | 2 | $R_{\text{div}}\propto-\sum p\log p$ | 多样性奖励 | [[ƒ03 损失函数#F-15 熵\|F-15]] |
> | 3 | $\beta D_{\mathrm{KL}}(\pi\Vert\pi_{\text{ref}})$ | 别跑太远 | [[ƒ03 损失函数#F-16 KL 散度\|F-16]] |

### 1. 设定

点云基础模型已有强表示，但少样本下监督微调（SFT）会过拟合。用**强化微调**（RFT）替代：把"生成答案"当序列决策，用奖励优化。

### 2. 奖励构造

$$
R_{\text{total}}=\alpha R_{\text{accuracy}}+\beta R_{\text{diversity}}
$$

（卡片式 16）

- $R_{\text{accuracy}}$：答案是否正确，$R_{\text{acc}}=\mathbb{1}[\hat y=y]$；
- $R_{\text{diversity}}$：鼓励输出/推理路径不塌缩到单一模式，常用负熵或成对差异：

$$
R_{\text{div}}\propto -\sum_{c}p_c\log p_c\quad\text{或}\quad \frac{1}{|\mathcal{B}|^2}\sum_{i,j}\big(1-\cos(\mathbf{h}_i,\mathbf{h}_j)\big)
$$

### 3. 优化目标

策略梯度（REINFORCE 形式）：

$$
\nabla_\theta J=\mathbb{E}_{\hat y\sim\pi_\theta}\big[R_{\text{total}}\,\nabla_\theta\log\pi_\theta(\hat y\mid x)\big]
$$

实践中加基线 $b$ 降方差、加 KL 约束防止偏离参考策略太远：

$$
\mathcal{L}=-\mathbb{E}\big[(R-b)\log\pi_\theta\big]+\beta\,\mathrm{KL}\big(\pi_\theta\,\|\,\pi_{\text{ref}}\big)
$$

### 4. 为什么少样本下 RFT 优于 SFT

SFT 只最大化"正确序列"的似然，等价于最小化交叉熵——在 $K$ 极小时易记住训练样本。RFT 优化的是**期望奖励**，奖励里含多样性项，等于给解空间加了"不要塌缩"的约束，泛化更好。

### 5. 代价

奖励设计是手工的，$\alpha/\beta$ 需调；策略梯度方差大，样本效率低于 SFT。

> [!warning] 推导的边界
> ① 只有"答案可自动判对错"的任务能用 accuracy 奖励，开放生成任务无法直接用；② 多样性奖励过强会奖励错误但罕见的答案，与 accuracy 冲突；③ 上述奖励与策略梯度为按描述重建〔推断〕，具体实现（PPO/GRPO、奖励模型还是规则奖励）须回原件核对。
>
> 证据："强化微调 + 精度奖励与分散奖励、首个面向点云"取自卡片〔原文〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 概念：[[强化微调 RFT]] [[点云表征]]
- 领域：[[三维点云]]
- 同路线：[[10 ACSESS]] [[12 Hebbian Memory Routing]] [[14 SWIFT]] [[15 Pain Assessment]] [[16 Federated Seizure]] [[23 Less is More]]

## 溯源

源报告：[[2024-2026 小样本学习调研报告#4.3.1 点云表示学习的强化微调]]
