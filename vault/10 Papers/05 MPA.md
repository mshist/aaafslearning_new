---
type: paper
title: "MPA: Multimodal Prototype Augmentation for Few-Shot Learning"
short: "MPA"
authors: ["Liwen Wu", "Wei Wang", "Lei Zhao", "Zhan Gao", "Qika Lin", "Shaowen Yao", "Zuozhu Liu", "Bin Pu"]
year: 2026
venue: arXiv
arxiv: "2602.10143"
doi: ""
status: preprint
method_family: "Generation-based"
application: []
tags: [paper, method/generation-based]
cssclasses: [paper-card]
key_finding: "5-way 1-shot单域/跨域分别领先12.29%/24.56%"
source_file: "科研/调研报告论文/2602.10143.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "LLM语义增强+多视图增强+不确定类吸收器"
---
# MPA: Multimodal Prototype Augmentation for Few-Shot Learning

> [!abstract] 一句话结论
> 5-way 1-shot单域/跨域分别领先12.29%/24.56%

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Liwen Wu / Wei Wang / Lei Zhao / Zhan Gao / Qika Lin / Shaowen Yao / Zuozhu Liu / Bin Pu |
| 出处 | arXiv · arXiv:2602.10143 · 2026 |
| 技术路线 | [[Generation-based 生成式增强]] |
| 应用领域 | — |
| 报告位置 | 3 核心技术演进分析 / 3.2 多模态融合与原型增强 / 3.2.2 大语言模型驱动的语义原型增强 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2602.10143.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2602.10143.pdf#height=850]]

## 方法要点

**核心方法**：LLM语义增强+多视图增强+不确定类吸收器

Liwen Wu等人提出的MPA框架通过三个核心组件极大地丰富了原型表示[5]。基于LLM的多变体语义增强利用大语言模型生成多样化的类别描述，并通过CLIP文本编码器投影到共享语义空间。层次化多视图增强通过自然增强与多视图增强模拟视角距离、相机角度和光照条件的变化。自适应不确定类吸收器则通过插值和高斯采样引入不确定类以缓解类别干扰。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 4 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{p}_c=\frac{1}{K'}\sum E_T(d_c^k)$ | 语义原型 | [[ƒ04 原型与类表示#F-25 语义原型（用文字当类的表示）\|F-25]] |
> | 2 | $\mathbf{p}^*=\alpha\mathbf{p}+(1-\alpha)\mathbf{v}$ | 语义与视觉融合 | [[ƒ04 原型与类表示#F-25 语义原型（用文字当类的表示）\|F-25]] |
> | 3 | $\mathbf{v}_c=\frac{1}{KV}\sum\sum f(A_j(x_i))$ | 多视图均值 | [[ƒ04 原型与类表示#F-23 均值原型，以及它为什么能降噪\|F-23]] |
> | 4 | $\mathbf{p}_{\text{unc}}\sim\mathcal{N}(\mu,\sigma^2 I)$ | 不确定类吸收器 | [[ƒ06 估计与统计#F-37 高斯类条件 → 二次判别（为什么 $-d^2$ 等价于高斯假设）\|F-37]] |

### 1. 设定

少样本分类，$K$ 极小。MPA 从三个方向补足原型：语义（LLM）、视图（增强）、干扰类（不确定类）。

### 2. 语义原型

LLM 为类 $c$ 生成 $K'$ 个描述 $d_c^k$，经 CLIP 文本编码器投影：

$$
\mathbf{p}_c=\frac{1}{K'}\sum_{k=1}^{K'}E_T(d_c^k)
$$

（卡片式 2）注意这里的 $K'$ 是**描述数**，不是样本数——语义原型完全不需要图像。

### 3. 视觉—语义融合

$$
\mathbf{p}_c^*=\alpha\,\mathbf{p}_c+(1-\alpha)\,\mathbf{v}_c
$$

（卡片式 3）$\mathbf{v}_c$ 为图像原型（支持样本特征均值），$\alpha$ 平衡两侧。$\alpha\to1$ 时纯语义（零样本），$\alpha\to0$ 时纯视觉（标准原型网络）。

### 4. 多视图增强

对支持样本做视角/光照/相机角度的模拟增强：

$$
\mathbf{v}_c=\frac{1}{K\cdot V}\sum_{i=1}^{K}\sum_{j=1}^{V}f\big(A_j(x_i)\big)
$$

$A_j$ 为第 $j$ 种增强算子，$V$ 为视图数。分母是 $K\cdot V$，即增强样本与原始样本等权。

### 5. 不确定类吸收器

引入一个"不确定类"原型，让模棱两可的查询落到它上面而非污染真实类：

$$
\mathbf{p}_{\text{unc}}\sim\mathcal{N}\big(\mu_{\text{interp}},\ \sigma^2 I\big)
$$

其中 $\mu_{\text{interp}}$ 为各类原型之间的插值点（类间模糊区）。分类时类别集扩充为 $\{1..C\}\cup\{\text{unc}\}$。

### 6. 为什么三项互补

- 语义补"类别名先验"，解决 $K=1$ 时视觉原型方差大的问题；
- 多视图补"类内方差"，解决单视角采样偏差；
- 不确定类补"类间重叠"，把无法判定的样本隔离，避免其拉偏原型。

> [!warning] 推导的边界
> ① LLM 生成的描述可能包含错误属性，会直接进原型；② $\alpha$ 需按 $K$ 调（$K$ 大时视觉更可信）；③ 不确定类原型靠插值构造，类间边界非线性时插值点无意义。
>
> 证据：式 (2)(3) 与三个组件的功能取自卡片〔原文〕；多视图池化与不确定类构造为按描述重建〔推断〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Generation-based 生成式增强]]
- 概念：[[原型网络 Prototypical Networks]] [[多模态大模型 MLLM]] [[数据增强]]
- 同路线：[[07 IMPRESS]] [[20 Skeleton GenAug]] [[21 MobileVISTA]] [[22 Accident Anticipation]] [[27 Clean-Label Backdoor]]

## 溯源

源报告：[[2024-2026 小样本学习调研报告#3.2.2 大语言模型驱动的语义原型增强]]
