---
type: paper
title: "FLARE: Few-shot Learning-based Adaptive Reflective Engine"
short: "FLARE"
authors: ["Dhanasekar Sundararaman", "Bharat Gandhi", "Aashna Garg", "Minjie Li"]
year: 2026
venue: arXiv
arxiv: "2608.02919"
doi: ""
status: preprint
method_family: "Model-based"
application: []
tags: [paper, method/model-based]
cssclasses: [paper-card]
key_finding: "在全部任务-模型对上优于GEPA，HotPotQA最高+14.2点"
source_file: "科研/调研报告论文/2608.02919.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "反射机制+少量参考示例优化指令"
---
# FLARE: Few-shot Learning-based Adaptive Reflective Engine

> [!abstract] 一句话结论
> 在全部任务-模型对上优于GEPA，HotPotQA最高+14.2点

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Dhanasekar Sundararaman / Bharat Gandhi / Aashna Garg / Minjie Li |
| 出处 | arXiv · arXiv:2608.02919 · 2026 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | — |
| 报告位置 | 3 核心技术演进分析 / 3.1 范式转型：从专用微调到通用嵌入 / 3.1.2 多模态大语言模型的上下文学习能力 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2608.02919.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2608.02919.pdf#height=850]]

## 方法要点

**核心方法**：反射机制+少量参考示例优化指令

针对这一挑战，Dhanasekar Sundararaman等人开发了FLARE框架[3]。该框架利用高级反射机制和少量参考示例来优化指令，通过战略性的小样本学习优化最大化LLM的潜力。在HotPotQA、MedQA、2WikiMultiHopQA、工具调用以及GoEmotions多标签情感分类等基准测试中，FLARE在GPT-5系列模型上于每一组任务-模型配对中均胜出，其中HotPotQA上取得最高+14.2点的增益，工具调用准确率达到87.0%，并在GoEmotions上仅使用100个验证样本即达到峰值性能。该方法证明了精细化的指令优化仍然是提升少样本条件下模型推理能力的关键途径。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $p\propto\exp(\cos(f(x),\mathbf{w}_c)/T)$ | 提示决定分类器 | [[ƒ09 适配与提示#F-53 提示向量与文本分类器（CoOp）\|F-53]] |
> | 2 | $I^\star=\arg\max$ 验证集表现 | 用验证集选提示 | [[ƒ10 指标与选择#F-63 主动学习的不确定性度量\|F-63]] |

### 1. 设定

提示/指令优化：给定任务与少量参考示例，改写指令使 LLM 表现更好。FLARE 用**反射机制**（模型自己批评输出）+ 少量示例迭代改进指令。

### 2. 形式化

记指令为 $I$，候选集 $\mathcal{C}$，评估集 $\mathcal{V}$（$|\mathcal{V}|$ 很小，卡片提到 100 个验证样本即可达峰）。

$$
I^\star=\arg\max_{I\in\mathcal{C}}\ \frac{1}{|\mathcal{V}|}\sum_{(x,y)\in\mathcal{V}}\mathbb{1}\big[f(x;I)=y\big]
$$

### 3. 迭代（反射）

$$
I_{t+1}=\mathrm{LLM}\big(I_t,\ \{(x_i,y_i,\hat y_i)\}_{i\in\mathcal{B}_t}\big)
$$

其中 $\hat y_i=f(x_i;I_t)$，输入里同时给"当前指令 + 一批失败样例 + 模型自己的输出"，让 LLM 生成改进指令。$\mathcal{B}_t$ 是当前指令下的错误样本子集（失败驱动）。

### 4. 为什么"少量示例"就够

指令空间的改进是**离散、低维**的：有效的改动集中在少数几个表述（角色设定、输出格式、约束条件）。因此优化所需的评估样本量由"指令空间的复杂度"决定，而不是任务数据量——这是 $|\mathcal{V}|=100$ 能达峰的原因〔原文〕。

### 5. 与提示学习（CoOp 类）的区别

CoOp 优化连续向量（梯度法），FLARE 优化**自然语言指令**（离散搜索 + LLM 作为 proposer）。前者参数少但不可解释，后者可解释但依赖 LLM 的生成质量。

> [!warning] 推导的边界
> ① 目标是离散不可导的，只能靠搜索，样本效率取决于 proposer 质量；② 在 100 个验证样本上选最优指令，存在**选择过拟合**（验证集即测试集时增益被高估）；③ 反射依赖模型能识别自己的错误，弱模型上会退化。
>
> 证据："反射机制 + 少量参考示例优化指令、HotPotQA +14.2、100 样本达峰"取自摘要与要点〔原文〕；形式化为本文归纳〔推断〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 概念：[[上下文学习 ICL]] [[指令优化]]
- 同路线：[[02 FewMMBench]] [[06 VISION]] [[08 Neural Force Field]] [[09 NeuFS]] [[11 Compositional CFSL]] [[24 ICL as Bayesian]] [[25 Meta-Sel]] [[26 FairTPT]]

## 溯源

源报告：[[2024-2026 小样本学习调研报告#3.1.2 多模态大语言模型的上下文学习能力]]
