---
type: paper
title: "FewMMBench: A Benchmark for Multimodal Few-Shot Learning"
short: "FewMMBench"
authors: ["Mustafa Dogan", "Ilker Kesen", "Iacer Calixto", "Aykut Erdem", "Erkut Erdem"]
year: 2026
venue: arXiv
arxiv: "2602.21854"
doi: ""
status: preprint
method_family: "Model-based"
application: []
tags: [paper, method/model-based]
cssclasses: [paper-card]
key_finding: "指令微调模型零样本强，额外演示或CoT收益有限甚至倒退"
source_file: "科研/调研报告论文/2602.21854.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "评估26个开源MLLMs的ICL与CoT提示"
---
# FewMMBench: A Benchmark for Multimodal Few-Shot Learning

> [!abstract] 一句话结论
> 指令微调模型零样本强，额外演示或CoT收益有限甚至倒退

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Mustafa Dogan / Ilker Kesen / Iacer Calixto / Aykut Erdem / Erkut Erdem |
| 出处 | arXiv · arXiv:2602.21854 · 2026 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | — |
| 报告位置 | 3 核心技术演进分析 / 3.1 范式转型：从专用微调到通用嵌入 / 3.1.2 多模态大语言模型的上下文学习能力 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2602.21854.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2602.21854.pdf#height=850]]

## 方法要点

**核心方法**：评估26个开源MLLMs的ICL与CoT提示

多模态大语言模型的崛起推动了小样本学习向基于上下文的推理转移。然而，这种转移并非一帆风顺。Mustafa Dogan等人发布的FewMMBench基准系统评估了来自六个模型家族的26个开源权重MLLMs[2]。研究发现虽然指令微调模型在零样本下表现强劲，但在引入额外演示或思维链推理时，其收益有限甚至出现性能倒退；基于检索的演示策略和增加上下文长度带来的增益同样有限。这一现象揭示了当前多模态模型在处理少样本提示时的局限性，即简单的示例堆砌并不能直接转化为推理能力的提升。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathrm{Acc}=\frac1N\sum\mathbb{1}$ | 主指标 | [[ƒ10 指标与选择#F-61 准确率与平衡准确率\|F-61]] |
> | 2 | $\Delta=\mathrm{Acc}(c_2)-\mathrm{Acc}(c_1)$ | 增益的定义 | [[ƒ07 泛化与误差分解#F-45 跨域 gap 与性能分解\|F-45]] |

这是基准论文，推导的价值在于**把"加演示/加 CoT 是否有用"写成可测量的量**，而不是给出新方法。

### 1. 评测设定

模型 $f$、任务 $\mathcal{T}$、提示构造方式 $c\in\{\text{zero-shot},\text{few-shot},\text{CoT},\text{retrieval}\}$。指标：

$$
\text{Acc}(f,\mathcal{T},c)=\frac{1}{|\mathcal{D}_{\mathcal{T}}|}\sum_{(x,y)\in\mathcal{D}_{\mathcal{T}}}\mathbb{1}\big[f(x;c)=y\big]
$$

### 2. 增益的定义

$$
\Delta(c_1\to c_2)=\text{Acc}(f,\mathcal{T},c_2)-\text{Acc}(f,\mathcal{T},c_1)
$$

卡片报告的核心现象是：对指令微调模型，$\Delta(\text{zero-shot}\to\text{few-shot})\le 0$ 在相当多的任务-模型对上成立。

### 3. 为什么会倒退

上下文长度增加带来三个效应：

$$
\Delta=\underbrace{\Delta_{\text{信息}}}_{\text{示例提供任务线索}>0}+\underbrace{\Delta_{\text{干扰}}}_{\text{示例引入偏差}<0}+\underbrace{\Delta_{\text{长度}}}_{\text{长上下文稀释注意力}<0}
$$

指令微调模型已从训练中见过大量任务格式，$\Delta_{\text{信息}}$ 很小；而示例的**选择偏差**（示例分布与测试分布不一致）与长上下文的位置偏差会主导，使总增益变负。

### 4. 可检验的推论

- 若 $\Delta_{\text{干扰}}$ 主导，则"随机选的示例"应比"精心选的示例"更差 → 与检索式示例增益有限的观察一致〔原文〕；
- 若 $\Delta_{\text{长度}}$ 主导，则同数量示例下更短的示例应更好；
- 若 $\Delta_{\text{信息}}$ 主导，则弱模型（未指令微调）的增益应显著更大。

> [!warning] 推导的边界
> 上式为**现象分解**，不是论文给出的公式；它是把观测归纳成可检验假设的工具。引用时应引具体实验结论（26 个模型、6 个家族）。
>
> 证据：评测规模与"额外演示/CoT 收益有限甚至倒退"取自摘要与要点〔原文〕；三项分解为本文归纳〔推断〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 概念：[[上下文学习 ICL]] [[多模态大模型 MLLM]] [[思维链 CoT]]
- 同路线：[[03 FLARE]] [[06 VISION]] [[08 Neural Force Field]] [[09 NeuFS]] [[11 Compositional CFSL]] [[24 ICL as Bayesian]] [[25 Meta-Sel]] [[26 FairTPT]]
## 报告中的其他提及

- 尽管多模态大语言模型在零样本条件下表现优异，但研究表明其在少样本提示场景下仍存在显著局限。Mustafa Dogan等人的FewMMBench基准测试揭示，引入额外演示或思维链推理时，模型收益有限甚至出现性能倒退，基于检索的演示和更大的上下文同样收益有限[2]。这一现象表明，当前的模型架构和训练范式尚未完全适应少样本提示的学习模式，简单的示例堆砌无法直接转化为推理能力的提升。


## 溯源

源报告：[[2024-2026 小样本学习调研报告#3.1.2 多模态大语言模型的上下文学习能力]]
