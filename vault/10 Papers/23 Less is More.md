---
type: paper
title: "Less is More: Rethinking Few-Shot Learning and Recurrent Neural Nets"
short: "Less is More"
authors: ["Deborah Pereg", "Martin Villiger", "Brett Bouma", "Polina Golland"]
year: 2022
venue: arXiv
arxiv: "2209.14267"
doi: ""
status: preprint
method_family: "Optimization-based"
application: []
tags: [paper, method/optimization-based]
cssclasses: [paper-card]
key_finding: "提升样本效率、泛化与时间复杂度表现"
source_file: "科研/调研报告论文/2209.14267.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "AEP理论保证+降熵循环神经网络"
---
# Less is More: Rethinking Few-Shot Learning and Recurrent Neural Nets

> [!abstract] 一句话结论
> 提升样本效率、泛化与时间复杂度表现

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Deborah Pereg / Martin Villiger / Brett Bouma / Polina Golland |
| 出处 | arXiv · arXiv:2209.14267 · 2022 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | — |
| 报告位置 | 5 理论框架与方法论创新 / 5.1 信息论视角下的理论保证 / 5.1.1 渐近均分性质下的学习理论 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2209.14267.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2209.14267.pdf#height=850]]

## 方法要点

**核心方法**：AEP理论保证+降熵循环神经网络

Deborah Pereg等人从信息论的角度重新思考了小样本学习[23]。该研究提供了渐近均分性质下的可靠学习理论保证，并给出了泛化误差随样本量变化的刻画，进而提出用于小样本学习的降熵循环神经网络算法。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 3 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\min\mathbb{E}[\ell]\ \text{s.t.}\ I(X;E(X))\le R$ | 约束形式（信息瓶颈） | [[ƒ03 损失函数#F-16 KL 散度\|F-16]] |
> | 2 | $\min\mathbb{E}[\ell]+\beta I(X;E(X))$ | 拉格朗日形式 | [[ƒ03 损失函数#F-16 KL 散度\|F-16]] |
> | 3 | $\beta$ 项 = 正则 | 约束转惩罚 | [[ƒ03 损失函数#F-20 L2 正则 / 权重衰减\|F-20]] |

卡片的键名是 "23 Less is More"（信息论视角的小样本学习）。

### 1. 出发点：渐近均分性质（AEP）

对长度为 $n$ 的序列，若其经验熵收敛到 $H(X)$，则典型集大小约为 $2^{nH(X)}$。含义：**"有用信息"的量由熵决定，不由样本数决定**。若表示 $E(X)$ 的熵被压到 $R$ 比特，则覆盖该表示所需样本量按 $2^{R}$ 增长，而不是按原始维度增长。

### 2. 约束优化形式

$$
\min_{E,D}\;\mathbb{E}\big[\ell\big(D(E(X)),Y\big)\big]\quad\text{s.t.}\quad I\big(X;E(X)\big)\le R
$$

（卡片式 17）$E$ 为编码器、$D$ 为解码/判别器。约束把"表示携带多少关于输入的信息"限住，等价于限制模型容量。

### 3. 拉格朗日形式

$$
\min_{E,D}\;\mathbb{E}[\ell]+\beta\, I\big(X;E(X)\big)
$$

$\beta$ 是容量-精度折中系数。$I(X;E(X))$ 可用变分上界近似（如 $D_{\mathrm{KL}}(q(e\mid x)\|p(e))$），这就是 VAE 类目标的来源。

### 4. 为什么"更少"更好

泛化误差含 $O(\sqrt{\text{容量}/n})$ 项。压 $I(X;E(X))$ 直接压容量，在 $n$ 极小时收益最大。这正是"Less is More"的数学内容：不是样本更少，是**表示携带的信息更少**。

### 5. 降熵 RNN

把熵正则加进循环网络的隐状态更新：$h_t=\mathrm{RNN}(h_{t-1},x_t)$ 上约束 $I(h_t;x_{1:t})$，使隐状态只保留任务相关信息，丢弃冗余。

> [!warning] 推导的边界
> ① 互信息在高维下难估，变分上界会引入偏差；② $\beta$ 过大会把判别信息一起压掉（欠拟合）；③ 上述为按"信息约束 + 降熵"描述重建的形式，具体估方法与网络结构须回原件核对。
>
> 证据："渐近均分性质给出理论保证、降熵 RNN"取自卡片〔原文〕；约束形式与拉格朗日为信息瓶颈通用形式〔通用形式〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 概念：[[信息论]] [[循环神经网络 RNN]] [[泛化理论]]
- 同路线：[[10 ACSESS]] [[12 Hebbian Memory Routing]] [[14 SWIFT]] [[15 Pain Assessment]] [[16 Federated Seizure]] [[19 PointRFT]]
## 报告中的其他提及

- 小样本学习的理论基础仍在发展中。尽管已有研究从信息论角度提供了渐近性质下的学习保证[23]，并给出了上下文学习的有限样本泛化界[24]，但非渐近条件下的紧致泛化界仍难以获得。特别是在跨域迁移场景下，域偏移的建模与补偿机制尚未形成统一的理论框架。这使得小样本学习在安全关键应用中的部署面临可靠性挑战。


## 溯源

源报告：[[2024-2026 小样本学习调研报告#5.1.1 渐近均分性质下的学习理论]]
