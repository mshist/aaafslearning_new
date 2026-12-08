---
type: paper
title: "Generative Data Augmentation for Skeleton Action Recognition"
short: "Skeleton GenAug"
authors: ["Xu Dong", "Wanqing Li", "Anthony Adeyemi-Ejeye", "Andrew Gilbert"]
year: 2026
venue: arXiv
arxiv: "2604.14933"
doi: ""
status: preprint
method_family: "Generation-based"
application: ["动作识别"]
tags: [paper, method/generation-based]
cssclasses: [paper-card]
key_finding: "少量样本下生成高保真序列并提升下游识别"
source_file: "科研/调研报告论文/2604.14933.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "Transformer条件生成骨架序列"
---
# Generative Data Augmentation for Skeleton Action Recognition

> [!abstract] 一句话结论
> 少量样本下生成高保真序列并提升下游识别

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Xu Dong / Wanqing Li / Anthony Adeyemi-Ejeye / Andrew Gilbert |
| 出处 | arXiv · arXiv:2604.14933 · 2026 |
| 技术路线 | [[Generation-based 生成式增强]] |
| 应用领域 | [[动作识别]] |
| 报告位置 | 4 跨领域应用进展 / 4.4 其他应用场景 / 4.4.1 生成式数据增强在动作识别中的应用 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2604.14933.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2604.14933.pdf#height=850]]

## 方法要点

**核心方法**：Transformer条件生成骨架序列

Xu Dong等人针对骨架动作识别，提出了基于Transformer的条件生成管道[20]。该方法能够在仅有少量训练样本的情况下合成高保真度的骨架序列，显著提升了下游任务的泛化能力。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\min_G\max_D\mathbb{E}\log D+\mathbb{E}\log(1-D(G))$ | 条件 GAN | [[ƒ08 生成与流#F-51 GAN 的极小极大目标\|F-51]] |
> | 2 | $\mathcal{L}_G=\mathbb{E}\log D+\lambda\mathcal{L}_{\text{phys}}$ | 物理一致性约束 | [[ƒ03 损失函数#F-21 多任务加权总损失\|F-21]] |

### 1. 设定

骨架动作识别：输入是关节坐标序列 $\mathbf{X}\in\mathbb{R}^{T\times J\times 3}$（$T$ 帧、$J$ 关节）。少样本下类别覆盖不足，用**条件生成**合成新序列。

### 2. 条件生成

给定类别标签 $c$（或其嵌入 $\mathbf{e}_c$），生成器产生序列：

$$
\hat{\mathbf{X}}=G_\theta(\mathbf{z},\mathbf{e}_c),\qquad \mathbf{z}\sim\mathcal{N}(0,I)
$$

用 Transformer 解码，逐帧自回归或一次性生成整段。

### 3. 训练目标

$$
\mathcal{L}_G=\underbrace{\mathbb{E}\big[\log D_\phi(\mathbf{X},c)\big]}_{\text{对抗}}+\underbrace{\lambda\,\mathbb{E}\big\|\mathbf{X}-\hat{\mathbf{X}}\big\|_1}_{\text{重建}}
$$

判别器 $D_\phi$ 需同时判"真假"与"类别是否匹配"：

$$
\mathcal{L}_D=\mathbb{E}\big[\log D(\mathbf{X},c)\big]+\mathbb{E}\big[\log\big(1-D(\hat{\mathbf{X}},c)\big)\big]
$$

L1 项保证生成的关节轨迹物理上合理（不飘移），对抗项保证多样性。

### 4. 物理一致性约束

骨架序列的额外约束（关节长度不变、速度平滑）：

$$
\mathcal{L}_{\text{phys}}=\sum_t\big\|\,\|\mathbf{X}_{t,j}-\mathbf{X}_{t,k}\|-l_{jk}\big\|^2+\lambda_v\sum_t\big\|\mathbf{X}_{t+1}-2\mathbf{X}_t+\mathbf{X}_{t-1}\big\|^2
$$

第一项保持骨长，第二项惩罚加速度突变。

### 5. 为什么提升下游

合成样本扩大了类内覆盖：分类器在"同一动作的不同执行风格"上见到更多变化，决策边界更平滑。等价于对类条件分布做了**核密度近似 + 采样**，与 KDE 扩样本同理，但覆盖的是"风格维度"而非"噪声维度"。

> [!warning] 推导的边界
> ① 生成质量受 $K$ 限制——生成器本身也要用少量样本训练，容易只学到均值；② 物理约束只保证关节合理，不保证动作语义正确；③ 合成样本与真实样本的分布差异会引入偏置，评测若只用真实样本，增益会小于训练时的观察。
>
> 证据："基于 Transformer 的条件生成、少量样本合成高保真骨架序列"取自要点〔原文〕；GAN 目标与物理约束为通用形式〔通用形式〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Generation-based 生成式增强]]
- 概念：[[数据增强]] [[骨架动作识别]]
- 领域：[[动作识别]]
- 同路线：[[05 MPA]] [[07 IMPRESS]] [[21 MobileVISTA]] [[22 Accident Anticipation]] [[27 Clean-Label Backdoor]]

## 溯源

源报告：[[2024-2026 小样本学习调研报告#4.4.1 生成式数据增强在动作识别中的应用]]
