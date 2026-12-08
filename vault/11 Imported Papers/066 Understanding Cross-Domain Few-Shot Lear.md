---
type: paper
title: "Understanding Cross-Domain Few-Shot Learning"
short: "Understanding Cross-Doma"
authors: []
year: 2020
venue: "arXiv 预印本 (arXiv:2006.09882)"
arxiv: "2006.09882"
doi: ""
status: preprint
method_family: "Optimization-based"
application: []
tags: [paper, import]
cssclasses: [paper-card]
key_finding: "系统分析跨域小样本中源域与目标域的差距，并给出缩小差距的做法"
source_file: "科研/第六周/2202.01339v3.pdf"
import_batch: "小样本学习论文"
text_chars: 139470
created: 2026-11-29
read_status: "未读"
core_method: "利用目标域少量无标签数据，在预训练阶段做自监督学习"
---
# Understanding Cross-Domain Few-Shot Learning

> [!abstract] 一句话结论
> 系统分析跨域小样本中源域与目标域的差距，并给出缩小差距的做法
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | — |
| 出处 | arXiv 预印本 · arXiv:2006.09882 · 2020 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | — |
| 原件 | [[_attachments/小样本学习论文/科研/第六周/2202.01339v3.pdf\|打开原件]] |
| 全文 | [[正文 · 066 Understanding Cross-Domain Few-Shot Lear]] |
| 原始目录 | 科研/第六周 |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/第六周/2202.01339v3.pdf#height=850]]

## 方法要点

- 利用目标域少量无标签数据，在预训练阶段做自监督学习
- 系统比较「源域预训练 + 目标域自监督」与纯源域预训练在 CD-FSL 上的差异
- 给出「什么时候值得用目标域数据」的经验结论，而非新结构

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathcal{L}_{\text{pre}}=\mathcal{L}_{\text{sup}}(\mathcal{D}_{\text{te}})+\mathcal{L}_{\text{ssl}}$ | 目标域自监督预训练 | [[ƒ03 损失函数#F-19 InfoNCE / 监督对比\|F-19]] |
> | 2 | $\mathcal{R}_{\text{tgt}}=\mathcal{R}_{\text{src}}+d_{\mathcal{H}}+\lambda^\star$ | 跨域误差分解 | [[ƒ07 泛化与误差分解#F-45 跨域 gap 与性能分解\|F-45]] |

### 1. 设定

两个阶段：**预训练**（源域大量标注）+ **元测试**（目标域 $N$-way $K$-shot）。跨域时 $p_{\text{src}}\ne p_{\text{tgt}}$。

该文问的是：预训练阶段**加不加目标域的无标注数据**，对最终少样本精度影响多大？

### 2. 目标域自监督预训练

若目标域有 $n_t$ 个无标注样本，加一个自监督损失：

$$
\mathcal{L}_{\text{pre}}=\mathcal{L}_{\text{sup}}(\mathcal{D}_{\text{src}})+\lambda\,\mathcal{L}_{\text{ssl}}\big(\mathcal{D}_{\text{tgt}}^{\text{unlab}}\big)
$$

$\mathcal{L}_{\text{ssl}}$ 为旋转预测 / 对比 / 重建等，不需要标签。

### 3. 为什么可能有用：误差分解

跨域少样本误差可分解为

$$
\mathcal{R}_{\text{tgt}}\;\approx\;\underbrace{\mathcal{R}_{\text{domain gap}}}_{\text{分布差异}}+\underbrace{\mathcal{R}_{\text{few-shot}}}_{\text{样本少}}+\underbrace{\mathcal{R}_{\text{task}}}_{\text{任务难度}}
$$

自监督预训练直接压第一项：它把特征分布往目标域拉，而不需要目标域标签。

### 4. 什么时候值得用

设目标域无标注数据量为 $n_t$，源域为 $n_s$。收益来自 $\mathcal{R}_{\text{domain gap}}$ 的下降，代价是 $\mathcal{L}_{\text{ssl}}$ 与监督损失可能冲突（表示被拉向"自监督友好"而非"分类友好"）。经验判据：

- 域差大（自然图像 → 医学/卫星）→ 收益显著；
- 域差小、源域数据充足 → 收益趋近于零甚至为负；
- $n_t$ 太小（几十张）→ 自监督学不到东西，退化为噪声。

### 5. 结论的性质

该文是**实证性理解**而非新结构：给的是"什么时候用、用多少"的经验曲线，不是可证明的界。

> [!warning] 推导的边界
> 上面三项分解是示意，不构成严格上界；判据是从实验趋势归纳的，不是定理。若要写进论文，应引实验结论而非这个分解式。
>
> 证据："利用目标域少量无标签数据做自监督、比较两种预训练策略、给出经验结论"取自摘要与要点〔原文〕。

## 摘要（原文）

Cross-domain few-shot learning (CD-FSL) has drawn increasing attention for handling large differences between the source and target domains–an important concern in real-world scenarios. To overcome these large differences, recent works have considered exploiting small-scale unlabeled data from the target domain during the pre-training stage. This data enables self-supervised pre-training on the target domain, in addition to supervised pre-training on the source domain. In this paper, we empirically investigate which pre-training is preferred based on domain similarity and few-shot difﬁculty of the target domain. We discover that the performance gain of self-supervised pre-training over supervised pre-training becomes large when the target domain is dissimilar to the source domain, or the target domain itself has low few-shot difﬁculty. We further design two pre-training schemes, mixed-supervised and two-stage learning, that improve performance. In this light, we present six ﬁndings for CD-FSL, which are supported by extensive experiments and analyses on three source and eight target benchmark datasets with varying levels of domain similarity and few-shot difﬁculty. Our code is available at https://github.com/sungnyun/understanding-cdfsl.

## 关键词（原文）

—

## 我的笔记

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 应用领域：—
- 同批次：[[导入总表 2026-11-29]]

## 溯源

- 原件路径：`D:\小样本学习论文` → 已归档至 `_attachments/小样本学习论文/科研/第六周/2202.01339v3.pdf`
- 全文抽取：[[正文 · 066 Understanding Cross-Domain Few-Shot Lear]]（139470 字）