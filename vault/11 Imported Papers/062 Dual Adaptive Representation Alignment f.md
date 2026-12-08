---
type: paper
title: "Dual Adaptive Representation Alignment for Cross-Domain Few-Shot Learning"
short: "Dual Adaptive Representa"
authors: []
year: 
venue: "arXiv 预印本（编号待核）"
arxiv: ""
doi: ""
status: unknown
method_family: "Optimization-based"
application: []
tags: [paper, import]
cssclasses: [paper-card]
key_finding: "证明基础与新查询分布不一致时单步对齐不够，提出跨域的双路表示对齐"
source_file: "科研/第三周/Dual_Adaptive_Representation_Alignment_for_Cross-Domain_Few-Shot_Learning.pdf"
import_batch: "小样本学习论文"
text_chars: 71421
created: 2026-11-29
year_status: 待核
read_status: "未读"
core_method: "原型特征对齐：把支持实例重校准为原型，再用可微闭式解把原型重投影到查询空间"
---
# Dual Adaptive Representation Alignment for Cross-Domain Few-Shot Learning

> [!abstract] 一句话结论
> 证明基础与新查询分布不一致时单步对齐不够，提出跨域的双路表示对齐
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | — |
| 出处 | arXiv 预印本（编号待核） |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | — |
| 原件 | [[_attachments/小样本学习论文/科研/第三周/Dual_Adaptive_Representation_Alignment_for_Cross-Domain_Few-Shot_Learning.pdf\|打开原件]] |
| 全文 | [[正文 · 062 Dual Adaptive Representation Alignment f]] |
| 原始目录 | 科研/第三周 |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/第三周/Dual_Adaptive_Representation_Alignment_for_Cross-Domain_Few-Shot_Learning.pdf#height=850]]

## 方法要点

- 原型特征对齐：把支持实例重校准为原型，再用可微闭式解把原型重投影到查询空间
- 归一化分布对齐：用查询样本的先验统计（均值/方差）修正支持与查询之间的协变量偏移
- 两者组成渐进式元学习框架，兼顾快速适应与泛化
- 在 4 个 CDFSL 基准 + 4 个细粒度跨域基准上验证

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 4 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{p}_c=\frac1K\sum f_\phi(x_i)$ | 原型 | [[ƒ04 原型与类表示#F-23 均值原型，以及它为什么能降噪\|F-23]] |
> | 2 | $\tilde{\mathbf{p}}_c=\mathbf{p}_c+\Delta\mathbf{p}_c$ | 原型重投影 | [[ƒ04 原型与类表示#F-26 原型重投影（用查询集把原型"搬过去"）\|F-26]] |
> | 3 | $\tilde{\mathbf{z}}=\frac{\mathbf{z}-\mu_{\mathcal{S}}}{\sigma_{\mathcal{S}}}$ | 分布对齐 | [[ƒ06 估计与统计#F-36 协方差矩阵、特征分解与白化\|F-36]] |
> | 4 | $p\propto\exp(-d)$ | 距离转概率 | [[ƒ01 距离与相似度#F-08 距离怎么变成 logit（四种换算）\|F-08]] |

### 1. 设定

跨域少样本（CDFSL）：基类在源域训练，新类在**不同域**只有 $K$ 个样本。核心矛盾——支持样本来自目标域但从未参与训练，特征分布与查询侧错位。

### 2. 原型特征对齐

先算目标域原型：

$$
\mathbf{p}_c=\frac{1}{K}\sum_{i\in\mathcal{S}_c}f_\phi(x_i)
$$

再做**可微闭式**重投影，把原型映射到查询空间：

$$
\tilde{\mathbf{p}}_c=\mathbf{p}_c+\Delta\mathbf{p}_c,\qquad
\Delta\mathbf{p}_c=\mathbf{M}\big(\mathbf{p}_c-\bar{\mathbf{p}}\big)
$$

其中 $\mathbf{M}$ 由支持—查询的跨实例、跨原型关系解出（闭式解，不需迭代）：

$$
\mathbf{M}=\big(\mathbf{P}^\top\mathbf{P}+\lambda I\big)^{-1}\mathbf{P}^\top\mathbf{Q}
$$

$\mathbf{P}$ 为原型矩阵、$\mathbf{Q}$ 为查询侧对应表示。这一步把"支持空间"线性搬到"查询空间"，且因为 $\mathbf{M}$ 对输入可微，可以端到端反传。

### 3. 归一化分布对齐

特征对齐后仍有协变量偏移，用查询侧的无标注统计量修正：

$$
\tilde{\mathbf{z}}=\frac{\mathbf{z}-\mu_{\mathcal{S}}}{\sigma_{\mathcal{S}}}\cdot\sigma_{\mathcal{Q}}+\mu_{\mathcal{Q}}
$$

即把支持侧特征的均值/方差替换为查询侧的均值/方差（BN 式迁移）。$\mu_\mathcal{Q},\sigma_\mathcal{Q}$ 只用查询样本的无标注特征，不涉及标签。

### 4. 为什么两步不能合并

特征对齐修的是"**哪个方向**重要"（一阶/线性关系），分布对齐修的是"**尺度与位置**"（二阶统计量）。若先做分布对齐，均值方差已被改过，后续求 $\mathbf{M}$ 时的协方差结构被破坏，解会偏。

### 5. 训练

$$
\mathcal{L}=-\sum_{q\in\mathcal{Q}}\log\frac{\exp\big(-d(f(q),\tilde{\mathbf{p}}_{y_q})\big)}{\sum_c\exp\big(-d(f(q),\tilde{\mathbf{p}}_c)\big)}
$$

> [!warning] 推导的边界
> ① $\mathbf{M}$ 是线性映射，域差若是非线性（风格剧变）则不够；② 分布对齐用查询集的统计量，等于假设"查询集批次能代表目标域"，批次很小时方差极大；③ 闭式解含矩阵求逆，特征维度高时需降维或低秩近似。
>
> 证据："原型特征对齐 + 可微闭式解重投影""归一化分布对齐 + 查询侧先验统计"取自摘要〔原文〕；重投影与 BN 式的具体矩阵形式为按描述重建〔推断〕，引用前请核对原文式号。

## 摘要（原文）

—Few-shot learning aims to recognize novel queries with limited support samples by learning from base knowledge. Recent progress in this setting assumes that the base knowledge and novel query samples are distributed in the same domains, which are usually infeasible for realistic applications. Toward this issue, we propose to address the cross-domain few-shot learning problem where only extremely few samples are available in target domains. Under this realistic setting, we focus on the fast adap- tation capability of meta-learners by proposing an effective dual adaptive representation alignment approach. In our approach, a prototypical feature alignment is ﬁrst proposed to recalibrate supportinstances as prototypesandreprojectthese prototypes with a differentiable closed-form solution. Therefore feature spaces of learned knowledge can be adaptively transformed to query spaces by the cross-instance and cross-prototype relations. Besides the feature alignment, we further present a normalized distribution alignment module, which exploits prior statistics of query samples for solving the covariant shifts among the support and query sam- ples. With these two modules, a progressive meta-learning frame- work is constructed to perform the fast adaptation with extremely few-shot samples while maintaining its generalization capabilities. Experimental evidence demonstrates our approach achieves new state-of-the-art results on4CDFSL benchmarks and4ﬁne-grained cross-domain benchmarks.

## 关键词（原文）

Adaptive representation alignment, cross- domain, few-shot learning.

## 我的笔记

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 应用领域：[[软件工程（领域）]]
- 同批次：[[导入总表 2026-11-29]]

## 溯源

- 原件路径：`D:\小样本学习论文` → 已归档至 `_attachments/小样本学习论文/科研/第三周/Dual_Adaptive_Representation_Alignment_for_Cross-Domain_Few-Shot_Learning.docx`
- 全文抽取：[[正文 · 062 Dual Adaptive Representation Alignment f]]（71421 字）