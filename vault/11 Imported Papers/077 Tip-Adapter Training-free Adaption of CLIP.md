---
type: paper
title: "Tip-Adapter: Training-free Adaption of CLIP"
short: "Tip-Adapter"
authors: []
year: 2022
venue: "ECCV 2022"
arxiv: "2207.09519"
doi: ""
status: published
method_family: "Optimization-based"
application: []
tags: [paper, import, inbox]
cssclasses: [paper-card]
key_finding: "把支持集做成 key-value 缓存并与零样本 logits 加权融合，免训练追平微调"
source_file: "收件箱/2207.09519v1.pdf"
import_batch: "2026-11-29 17:59"
text_chars: 58416
created: 2026-11-29
read_status: "在读"
core_method: "免训练：支持集特征 + one-hot 标签构成 key-value 缓存"
---
# Tip-Adapter: Training-free Adaption of CLIP

> [!abstract] 一句话结论
> 把支持集做成 key-value 缓存并与零样本 logits 加权融合，免训练追平微调
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | — |
| 出处 | ECCV 2022 · arXiv:2207.09519 · 2022 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | — |
| 原件 | [[_attachments/收件箱/2207.09519v1.pdf\|打开原件]] |
| 全文 | [[正文 · 077 Tip-Adapter Training-free Adaption of CLIP]] |
| 来源 | 收件箱/2207.09519v1.pdf |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/收件箱/2207.09519v1.pdf#height=850]]

## 方法要点

- 免训练：支持集特征 + one-hot 标签构成 key-value 缓存
- 预测 = 零样本 CLIP logits + $\alpha\exp(-\beta(1-xS^\top))L$ 的核加权项
- 对缓存做微调可再提升，且只需约 1/10 的 epoch

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $z_{\text{cache}}=\exp(-\beta(1-xS^\top))L$ | 缓存预测（零训练） | [[ƒ09 适配与提示#F-57 缓存模型（Tip-Adapter）\|F-57]] |
> | 2 | $1-\cos$ 当距离 | RBF 核的来源 | [[ƒ01 距离与相似度#F-02 L2 归一化 + 余弦相似度\|F-02]] |

### 1. 设定

CLIP 零样本：图像特征 $x=f(x)$，文本分类器 $W=[w_1,\dots,w_C]$（每类名嵌入），零样本 logits 为

$$
z_0=xW^\top
$$

支持集有 $n$ 个样本，特征 $S\in\mathbb{R}^{n\times d}$，标签 one-hot $L\in\{0,1\}^{n\times C}$。

### 2. 缓存预测

$$
z_{\text{cache}}=\exp\!\big(-\beta(1-xS^\top)\big)L
$$

$1-xS^\top$ 在归一化特征下等于 $\frac{1}{2}\|x-S_i\|^2$，所以这是高斯核加权投票：与查询越近的支持样本，投票权重越大。$\beta$ 是带宽的倒数。

### 3. 融合

$$
z=z_0+\alpha\,z_{\text{cache}},\qquad \hat y=\arg\max_c z_c
$$

$\alpha$ 平衡"预训练先验"与"支持集证据"，是唯一需要调的标量。

### 4. 免训练的含义

整个过程没有梯度更新：$S$ 与 $L$ 只是被存起来，预测时做一次矩阵乘。参数量增加为 0，训练成本为 0，代价是 $n$ 大时 $xS^\top$ 变成 $O(nd)$ 的推理开销。

### 5. 与"微调缓存"的关系

若允许训练，只调 $L$（把 one-hot 换成可学习矩阵 $L_\theta$），损失为交叉熵：

$$
\min_{L_\theta}\;-\sum_i\log\mathrm{softmax}\big(z_0+\alpha\exp(-\beta(1-x_iS^\top))L_\theta\big)_{y_i}
$$

参数量 $n\times C$，远比调 CLIP 小，且卡片指出只需约 1/10 的 epoch。

> [!warning] 推导的边界
> ① 核带宽 $\beta$ 固定，类别密度不同时权重失衡；② 缓存是**局部**估计，支持集外区域完全靠 $z_0$，这是后续 ProKeR 指出的边界偏差来源；③ 支持集有标注噪声时，错误标签会以核权重直接进入 logits，无任何平滑。
>
> 证据：预测式（零样本 + 核加权项）与"1/10 epoch"取自卡片要点〔原文〕；高斯核等价与融合形式为通用形式〔通用形式〕。

## 摘要（原文）

. Contrastive Vision-Language Pre-training, known as CLIP, has provided a new paradigm for learning visual representations us- ing large-scale image-text pairs. It shows impressive performance on downstream tasks by zero-shot knowledge transfer. To further enhance CLIP’s adaption capability, existing methods proposed to fine-tune ad- ditional learnable modules, which significantly improves the few-shot performance but introduces extra training time and computational re- sources. In this paper, we propose a Training-free adaption method for CLIP to conduct few-shot classification, termed as Tip-Adapter, which not only inherits the training-free advantage of zero-shot CLIP but also performs comparably to those training-required approaches. Tip-Adapter constructs the adapter via a key-value cache model from the few-shot training set, and updates the prior knowledge encoded in CLIP by fea- ture retrieval. On top of that, the performance of Tip-Adapter can be fur- ther boosted to be state-of-the-art on ImageNet by fine-tuning the cache model for 10× fewer epochs than existing methods, which is both effective and efficient. We conduct extensive experiments of few-shot classification on 11 datasets to demonstrate the superiority of our proposed methods. Code is released at https://github.com/gaopengcuhk/Tip-Adapter.

## 关键词（原文）

Vision-language learning, few-shot classification, cache model

## 我的笔记

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 应用领域：[[软件工程（领域）]]
- 导入批次：[[收件箱导入记录]]

## 溯源

- 原路径：`收件箱/2207.09519v1.pdf`
- 归档：`_attachments/收件箱/2207.09519v1.pdf`
- 全文抽取：[[正文 · 077 Tip-Adapter Training-free Adaption of CLIP]]（58416 字）