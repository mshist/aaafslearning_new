---
type: paper
title: "Advancing Graph Few-Shot Learning via In-Context Learning"
short: "VISION"
authors: ["Renchu Guan", "Yajun Wang", "Chunli Guo", "Bowen Cao", "Fausto Giunchiglia", "Wei Pang", "Yonghao Liu", "Xiaoyue Feng"]
year: 2026
venue: arXiv
arxiv: "2605.24410"
doi: ""
status: preprint
method_family: "Model-based"
application: []
tags: [paper, method/model-based]
cssclasses: [paper-card]
key_finding: "多个图基准上优于对比方法"
source_file: "科研/调研报告论文/2605.24410.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "免微调序列推理+双上下文融合+无监督任务生成"
---
# Advancing Graph Few-Shot Learning via In-Context Learning

> [!abstract] 一句话结论
> 多个图基准上优于对比方法

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Renchu Guan / Yajun Wang / Chunli Guo / Bowen Cao / Fausto Giunchiglia / Wei Pang / Yonghao Liu / Xiaoyue Feng |
| 出处 | arXiv · arXiv:2605.24410 · 2026 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | — |
| 报告位置 | 3 核心技术演进分析 / 3.3 图结构数据与物理推理 / 3.3.1 图小样本学习的序列推理重构 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2605.24410.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2605.24410.pdf#height=850]]

## 方法要点

**核心方法**：免微调序列推理+双上下文融合+无监督任务生成

图小样本学习致力于在仅有少量标记节点的情况下对新类别进行分类。Renchu Guan等人受大语言模型上下文学习能力的启发，提出了VISION模型[6]。该模型将图小样本学习重构为无需微调的序列推理问题，通过双上下文融合模块整合局部拓扑结构和全局任务依赖。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $p=\mathrm{softmax}(\mathbf{W}\mathbf{h}_q)$ | 输出层 | [[ƒ02 softmax 与概率化#F-09 softmax 本体，以及它为什么可以"平移不变"\|F-09]] |
> | 2 | $\mathbf{h}_q^{local}=\mathrm{AGG}(\mathcal{N}(q))$ | 双上下文聚合 | [[ƒ09 适配与提示#F-59 注意力（缩放点积）\|F-59]] |

### 1. 设定

图少样本：属性图 $\mathcal{G}$，仅有少量标注节点，要分类新类节点。VISION 把任务重构为**免微调的序列推理**（类比 LLM 的上下文学习）。

### 2. 序列化

把图转成一个 token 序列：支持节点在前（带标签），查询节点在后。节点表示经编码后拼成序列：

$$
\mathcal{X}=\big[\mathbf{h}_{s_1},\dots,\mathbf{h}_{s_k},\ \mathbf{h}_{q}\big]
$$

### 3. 双上下文融合

每个节点同时有**局部**（邻居聚合）与**全局**（任务级）两种上下文：

$$
\mathbf{h}_q^{local}=\mathrm{AGG}\big(\{\mathbf{h}_u:u\in\mathcal{N}(q)\}\big),\qquad
\mathbf{h}_q^{global}=\mathrm{Attn}\big(\mathbf{h}_q,\ \{\mathbf{h}_{s_i}\}\big)
$$

融合：

$$
\mathbf{h}_q=\mathrm{FFN}\big([\mathbf{h}_q^{local};\mathbf{h}_q^{global}]\big)
$$

（卡片式 4）

### 4. 推理

$$
p(y=c\mid q)=\mathrm{softmax}\big(\mathbf{W}\,\mathbf{h}_q\big)_c
$$

**无梯度更新**：新任务只需把支持节点拼进序列，前向一次。

### 5. 为什么"免微调"可行

图的局部结构（度数、邻居标签分布）本身携带强信号。当支持节点作为上下文进入注意力时，查询可以从它们"读"到同类节点的结构模式，等价于做了一次隐式的、以结构为条件的最近邻。这与文本 ICL 的机制同源：**上下文本身就是参数外的记忆**。

### 6. 无监督任务生成

训练时若标注任务不足，用图结构自监督构造任务（如遮掩节点属性做预测、按社区划分伪类），扩充 $p(\mathcal{T})$。

> [!warning] 推导的边界
> ① 序列长度随支持集线性增长，大图/多支持节点时上下文爆炸；② 全局注意力对支持集顺序敏感，需位置编码；③ 上述融合式为按"双上下文融合"描述重建〔推断〕，具体聚合算子须核对。
>
> 证据："重构为免微调序列推理、双上下文融合、无监督任务生成"取自要点〔原文〕；式 (4) 取自卡片公式。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 概念：[[上下文学习 ICL]] [[图神经网络 GNN]]
- 同路线：[[02 FewMMBench]] [[03 FLARE]] [[08 Neural Force Field]] [[09 NeuFS]] [[11 Compositional CFSL]] [[24 ICL as Bayesian]] [[25 Meta-Sel]] [[26 FairTPT]]

## 溯源

源报告：[[2024-2026 小样本学习调研报告#3.3.1 图小样本学习的序列推理重构]]
