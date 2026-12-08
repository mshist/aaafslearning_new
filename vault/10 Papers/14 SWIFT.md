---
type: paper
title: "Solving Semi-Supervised Few-Shot Learning from an Auto-Annotation Perspective"
short: "SWIFT"
authors: ["Tian Liu", "Anwesha Basu", "James Caverlee", "Shu Kong"]
year: 2025
venue: arXiv
arxiv: "2512.10244"
doi: ""
status: preprint
method_family: "Optimization-based"
application: []
tags: [paper, method/optimization-based]
cssclasses: [paper-card]
key_finding: "五个基准平均提升约5个准确率点"
source_file: "科研/调研报告论文/2512.10244.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "温度锐化+阶段性微调+开放数据检索"
---
# Solving Semi-Supervised Few-Shot Learning from an Auto-Annotation Perspective

> [!abstract] 一句话结论
> 五个基准平均提升约5个准确率点

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Tian Liu / Anwesha Basu / James Caverlee / Shu Kong |
| 出处 | arXiv · arXiv:2512.10244 · 2025 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | — |
| 报告位置 | 3 核心技术演进分析 / 3.5 持续学习与测试时适应 / 3.5.4 半监督小样本学习的自动标注视角 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2512.10244.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2512.10244.pdf#height=850]]

## 方法要点

**核心方法**：温度锐化+阶段性微调+开放数据检索

Tian Liu等人针对半监督小样本学习中视觉语言模型产生的扁平softmax分布问题，提出了SWIFT方法[14]。该方法通过温度sharpening和阶段性训练策略，有效利用了开放世界数据。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 3 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $p=\frac{\exp(z/T)}{\sum\exp(z/T)}$ | 温度锐化 | [[ƒ02 softmax 与概率化#F-10 温度参数 T\|F-10]] |
> | 2 | $\max_c p>\tau$ | 伪标签筛选 | [[ƒ10 指标与选择#F-63 主动学习的不确定性度量\|F-63]] |
> | 3 | $\mathcal{L}_{\text{sup}}+\lambda\mathcal{L}_{\text{unsup}}$ | 半监督总目标 | [[ƒ03 损失函数#F-21 多任务加权总损失\|F-21]] |

### 1. 问题

半监督少样本 + 视觉语言模型：CLIP 的 softmax 输出**过于扁平**（各类概率接近），导致伪标签不可靠，自训练无法推进。

### 2. 温度锐化

$$
P(y\mid\mathbf{x})=\frac{\exp(z_y/T)}{\sum_{k=1}^{K}\exp(z_k/T)}
$$

（卡片式 13）$T<1$ 时分布变尖，最大概率被放大。等价地，logits 被整体乘 $1/T$：

$$
z\;\to\;\frac{z}{T}\quad(T<1\Rightarrow\text{锐化})
$$

### 3. 伪标签与筛选

$$
\hat y=\arg\max_c P(y=c\mid x),\qquad \text{保留条件：}\;\max_c P(y=c\mid x)>\tau
$$

锐化后通过阈值 $\tau$ 的样本变多，伪标签池扩大。这是"温度"在该方法里的唯一作用——不是校准，是**提高通过率**。

### 4. 阶段性训练

分阶段：先用少量标注 + 开放数据检索的样本训，再加入高置信伪标签样本，逐步扩大。写成一般的自训练目标：

$$
\mathcal{L}=\underbrace{\mathcal{L}_{\text{sup}}(\mathcal{D}_L)}_{\text{有标注}}+\lambda\underbrace{\mathcal{L}_{\text{sup}}(\mathcal{D}_U,\hat Y)}_{\text{伪标签}}
$$

$\lambda$ 随阶段上升，避免早期错误伪标签污染。

### 5. 为什么锐化有风险

$T$ 小 → 置信度虚高，原本"不知道"的样本被强行赋标签，错误会自我强化。所以锐化必须与"阶段 + 阈值 + 检索样本"配合，单独用会让准确率下降。

> [!warning] 推导的边界
> ① 锐化破坏校准，若下游要用不确定度（拒绝预测、主动学习），不能用锐化后的概率；② $\tau$ 与 $T$ 耦合，两个超参实际只调一个自由度；③ "开放世界数据检索"引入外部分布，若检索质量差会引入系统性偏置。
>
> 证据：式 (13) 与"温度锐化 + 阶段性训练 + 开放数据检索"取自卡片〔原文〕；锐化风险为推导〔推断〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 概念：[[半监督学习]] [[视觉语言模型 VLM]] [[数据增强]]
- 同路线：[[10 ACSESS]] [[12 Hebbian Memory Routing]] [[15 Pain Assessment]] [[16 Federated Seizure]] [[19 PointRFT]] [[23 Less is More]]

## 溯源

源报告：[[2024-2026 小样本学习调研报告#3.5.4 半监督小样本学习的自动标注视角]]
