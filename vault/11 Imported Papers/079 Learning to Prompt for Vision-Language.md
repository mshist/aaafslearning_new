---
type: paper
title: "Learning to Prompt for Vision-Language Models"
short: "Learning to Prompt for V"
authors: ["Kaiyang Zhou"]
year: 2022
venue: "IJCV 2022"
arxiv: 2109.01134
doi: ""
status: published
method_family: "Model-based"
application: []
tags: [paper, import, inbox]
cssclasses: [paper-card]
key_finding: "提出上下文优化（CoOp）：用可学习提示替代手工模板适配 CLIP"
source_file: "收件箱/EBSCO-FullText-11_29_2026.pdf"
import_batch: "2026-11-29 17:59"
text_chars: 49933
created: 2026-11-29
read_status: "未读"
core_method: "把 prompt 里的 context words 变成可学习的连续向量（16 或 8 个 token）"
---
# Learning to Prompt for Vision-Language Models

> [!abstract] 一句话结论
> 提出上下文优化（CoOp）：用可学习提示替代手工模板适配 CLIP
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Kaiyang Zhou |
| 出处 | IJCV 2022 · arXiv:2109.01134 · 2022 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | — |
| 原件 | [[_attachments/收件箱/EBSCO-FullText-11_29_2026.pdf\|打开原件]] |
| 全文 | [[正文 · 079 Learning to Prompt for Vision-Language]] |
| 来源 | 收件箱/EBSCO-FullText-11_29_2026.pdf |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/收件箱/EBSCO-FullText-11_29_2026.pdf#height=850]]

## 方法要点

- 把 prompt 里的 context words 变成可学习的连续向量（16 或 8 个 token）
- 只调提示、冻结整个 CLIP，参数量极小
- 两种实现：unified context（全类共享）与 class-specific context（每类一套）

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{t}_c=[\mathbf{v}_1,\dots,\mathbf{v}_M,\mathrm{cls}_c]$ | 可学上下文 | [[ƒ09 适配与提示#F-53 提示向量与文本分类器（CoOp）\|F-53]] |
> | 2 | $\mathbf{w}_c=E_T(\mathbf{t}_c)$ | 文本分类器 | [[ƒ09 适配与提示#F-53 提示向量与文本分类器（CoOp）\|F-53]] |

这是 CoOp（Context Optimization）。

### 1. 从手工模板到可学向量

手工提示：`"a photo of a [CLASS]"`。把其中的 context words 换成 $M$ 个可学习向量：

$$
\mathbf{t}_c=\big[\mathbf{v}_1,\dots,\mathbf{v}_M,\ \text{cls}_c\big]
$$

$\mathbf{v}_m\in\mathbb{R}^{d}$，共 $M\times d$ 个参数（$M=16$ 或 $8$）。

### 2. 文本分类器

$$
\mathbf{w}_c=E_T(\mathbf{t}_c),\qquad
p(y=c\mid x)=\frac{\exp\big(\cos(f(x),\mathbf{w}_c)/T\big)}{\sum_{c'}\exp\big(\cos(f(x),\mathbf{w}_{c'})/T\big)}
$$

$E_T$ 为冻结的 CLIP 文本编码器，$f$ 为冻结的图像编码器。**只有 $\mathbf{v}_m$ 在训**。

### 3. 两种上下文

**统一上下文**（所有类共享）：

$$
\mathbf{t}_c=[\mathbf{v}_1,\dots,\mathbf{v}_M,\text{cls}_c]
$$

**类特定上下文**（每类一套）：

$$
\mathbf{t}_c=[\mathbf{v}_{c,1},\dots,\mathbf{v}_{c,M},\text{cls}_c]
$$

参数量从 $Md$ 增到 $C\cdot Md$。

### 4. 训练与两种上下文的取舍

$$
\min_{\{\mathbf{v}\}}\;-\frac{1}{|\mathcal{D}|}\sum_{(x,y)}\log p(y\mid x)
$$

统一上下文的参数少、泛化好，但表达力弱（无法表达类间差异）；类特定上下文拟合强，但在基类少时过拟合、新类上更差。这是 CoOp 的核心经验结论，也是 CoCoOp 要修的点。

> [!warning] 推导的边界
> ① 提示向量在嵌入空间里没有语义约束，学出的"词"不可解释；② 只在基类上训，base→new 的掉点来自"提示过拟合基类语义"，不是因为参数量大；③ 上述式子是 CoOp 的标准形式；该文为 IJCV 版本，是否含额外正则须核对。
>
> 证据："context words 变可学习连续向量（16/8 token）、只调提示冻结 CLIP、unified 与 class-specific 两种"取自要点〔原文〕。

## 摘要（原文）

Large pre-trained vision-language models like CLIP have shown great potential in learning representations that are transferable across a wide range of downstream tasks. Different from the traditional representation learning that is based mostly on discretized labels, vision-language pre-training aligns images and texts in a common feature space, which allows zero-shot transfer to a downstream task via prompting, i.e., classiﬁcation weights are synthesized from natural language describing classes of interest. In this work, we show that a major challenge for deploying such models in practice is prompt engineering, which requires domain expertise and is extremely time-consuming—one needs to spend a signiﬁcant amount of time on words tuning since a slight change in wording could have a huge impact on performance. Inspired by recent advances in prompt learning research in natural language processing (NLP), we propose Context Optimization (CoOp), a simple approach speciﬁcally for adapting CLIP-like vision-language models for downstream image recognition. Concretely, CoOp models a prompt’s context words with learnable vectors while the entire pre-trained parameters are kept ﬁxed. To handle different image recognition tasks, we provide two implementations of CoOp: uniﬁed context and class-speciﬁc context. Through extensive experiments on 11 datasets, we demonstrate that CoOp requires as few as one or two shots to beat hand-crafted prompts with a decent margin and is able to gain signiﬁcant improvements over prompt engineering with more shots, e.g., with 16 shots the average gain is around 15% (with the highest reaching over 45%). Despite being a learning-based approach, CoOp achieves superb domain generalization performance compared with the zero-shot model using hand-crafted prompts.

## 关键词（原文）

—

## 我的笔记

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 应用领域：[[软件工程（领域）]]
- 导入批次：[[收件箱导入记录]]

## 溯源

- 原路径：`收件箱/EBSCO-FullText-11_29_2026.pdf`
- 归档：`_attachments/收件箱/EBSCO-FullText-11_29_2026.pdf`
- 全文抽取：[[正文 · 079 Learning to Prompt for Vision-Language]]（49933 字）