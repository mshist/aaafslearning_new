---
type: paper
title: "Improving Graph Few-shot Learning with Hyperbolic Space and Denoising Diffusion"
short: "IMPRESS"
authors: ["Yonghao Liu", "Jialu Sun", "Wei Pang", "Fausto Giunchiglia", "Ximing Li", "Xiaoyue Feng", "Renchu Guan"]
year: 2026
venue: arXiv
arxiv: "2604.27462"
doi: ""
status: preprint
method_family: "Generation-based"
application: []
tags: [paper, method/generation-based]
cssclasses: [paper-card]
key_finding: "获得更紧致泛化界，多个基准持续领先"
source_file: "科研/调研报告论文/2604.27462.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "双曲空间节点表示+去噪扩散丰富支持集"
---
# Improving Graph Few-shot Learning with Hyperbolic Space and Denoising Diffusion

> [!abstract] 一句话结论
> 获得更紧致泛化界，多个基准持续领先

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Yonghao Liu / Jialu Sun / Wei Pang / Fausto Giunchiglia / Ximing Li / Xiaoyue Feng / Renchu Guan |
| 出处 | arXiv · arXiv:2604.27462 · 2026 |
| 技术路线 | [[Generation-based 生成式增强]] |
| 应用领域 | — |
| 报告位置 | 3 核心技术演进分析 / 3.3 图结构数据与物理推理 / 3.3.2 双曲空间表示与扩散去噪 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2604.27462.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2604.27462.pdf#height=850]]

## 方法要点

**核心方法**：双曲空间节点表示+去噪扩散丰富支持集

Yonghao Liu等人针对欧几里得空间的局限性，提出了IMPRESS框架[7]。该框架通过在双曲空间中学习节点表示并结合去噪扩散机制，丰富了支持集分布，获得了更紧致的泛化界。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 3 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $d_{\mathbb{H}}=\mathrm{arcosh}(1+2\frac{\Vert x-y\Vert^2}{(1-\Vert x\Vert^2)(1-\Vert y\Vert^2)})$ | 双曲距离 | [[ƒ01 距离与相似度#F-04 双曲距离（Poincaré 球）\|F-04]] |
> | 2 | $\mathbf{z}_t=\sqrt{\bar\alpha_t}\mathbf{z}_0+\sqrt{1-\bar\alpha_t}\epsilon$ | 扩散加噪 | [[ƒ08 生成与流#F-49 扩散的前向加噪\|F-49]] |
> | 3 | $\Vert\epsilon-\epsilon_\theta(\mathbf{z}_t,t)\Vert^2$ | 去噪损失 | [[ƒ08 生成与流#F-50 扩散的去噪损失\|F-50]] |

### 1. 设定

图少样本。欧氏空间难以表达层次/树状结构（节点间距离不满足三角不等式的场景），改用双曲空间。

### 2. 双曲距离

Poincaré 球模型下：

$$
d_{\mathbb{H}}(\mathbf{x},\mathbf{y})=\operatorname{arcosh}\!\left(1+2\frac{\|\mathbf{x}-\mathbf{y}\|^2}{\big(1-\|\mathbf{x}\|^2\big)\big(1-\|\mathbf{y}\|^2\big)}\right)
$$

（卡片式 5）当 $\|\mathbf{x}\|,\|\mathbf{y}\|\to1$（靠近球面）时分母趋 0，距离爆炸——这正是双曲空间"容量随半径指数增长"的来源：球面附近可以容纳指数多的点。

### 3. 为什么适合层次结构

双曲空间中等距嵌入一棵有 $n$ 个节点的树只需 $O(\log n)$ 维，而欧氏空间需要 $O(n)$ 维。图数据（社交网络、引文网络）常有幂律/层次结构，因此双曲表示更紧致——"更紧致的泛化界"来自这里〔原文〕。

### 4. 扩散增强

支持集太小 → 在双曲空间里用去噪扩散生成额外节点：

前向加噪：

$$
\mathbf{z}_t=\sqrt{\bar\alpha_t}\,\mathbf{z}_0+\sqrt{1-\bar\alpha_t}\,\boldsymbol{\epsilon}
$$

反向去噪（学一个网络预测噪声）：

$$
\mathcal{L}_{\text{diff}}=\mathbb{E}_{t,\mathbf{z}_0,\boldsymbol\epsilon}\Big\|\boldsymbol\epsilon-\boldsymbol\epsilon_\theta(\mathbf{z}_t,t)\Big\|^2
$$

生成时从 $\mathbf{z}_T\sim\mathcal{N}(0,I)$ 逐步去噪，得到合成节点，混入支持集。

### 5. 泛化界为什么更紧

泛化误差含 $O(\sqrt{\text{容量}/n})$ 项。双曲表示在同等表达能力下所需维度更低 → 假设空间的有效容量更小 → 同 $n$ 下界更紧。这是"双曲 + 扩散"能同时改善泛化的机制：**降容量**（双曲）+ **增样本**（扩散）。

> [!warning] 推导的边界
> ① 双曲空间的运算（加法、平均）不封闭，需用 Möbius 运算或切空间近似，实现易错；② 扩散生成在双曲上的噪声定义需与度量一致，用欧氏扩散会破坏几何；③ 双曲嵌入对数值精度敏感（分母趋 0）。
>
> 证据：式 (5) 与"双曲节点表示 + 去噪扩散 + 更紧泛化界"取自卡片〔原文〕；DDPM 目标与双曲容量性质为通用结论〔通用形式〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Generation-based 生成式增强]]
- 概念：[[双曲空间 Hyperbolic Space]] [[扩散模型 Diffusion]] [[图神经网络 GNN]]
- 同路线：[[05 MPA]] [[20 Skeleton GenAug]] [[21 MobileVISTA]] [[22 Accident Anticipation]] [[27 Clean-Label Backdoor]]

## 溯源

源报告：[[2024-2026 小样本学习调研报告#3.3.2 双曲空间表示与扩散去噪]]
