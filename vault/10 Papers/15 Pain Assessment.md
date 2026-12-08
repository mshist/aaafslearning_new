---
type: paper
title: "Few-Shot Learning for Personalised Automated Pain Assessment"
short: "Pain Assessment"
authors: ["Heinke Hihn", "Ibrahim Eisawy", "Patrick Thiam", "Hans A. Kestler", "Friedhelm Schwenker"]
year: 2026
venue: arXiv
arxiv: "2610.09692"
doi: ""
status: preprint
method_family: "Optimization-based"
application: ["医疗健康"]
tags: [paper, method/optimization-based]
cssclasses: [paper-card]
key_finding: "BioVid二分类85.75%、PMED 90.47%"
source_file: "科研/调研报告论文/2610.09692.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "主体级小样本适配"
---
# Few-Shot Learning for Personalised Automated Pain Assessment

> [!abstract] 一句话结论
> BioVid二分类85.75%、PMED 90.47%

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Heinke Hihn / Ibrahim Eisawy / Patrick Thiam / Hans A. Kestler / Friedhelm Schwenker |
| 出处 | arXiv · arXiv:2610.09692 · 2026 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | [[医疗健康（领域）]] |
| 报告位置 | 4 跨领域应用进展 / 4.1 医疗健康领域的应用 / 4.1.1 个性化疼痛评估 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2610.09692.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2610.09692.pdf#height=850]]

## 方法要点

**核心方法**：主体级小样本适配

小样本学习在医疗领域的应用展现了其解决数据稀缺问题的巨大潜力。Heinke Hihn等人将小样本学习应用于个性化疼痛评估[15]。通过主体级评估解决了人群分类器难以泛化的问题，在BioVid和SenseEmotion数据库中取得了显著的准确率提升。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\theta_s=\theta_0+\Delta_s$ | 任务内适应 | [[ƒ05 Episode 与元学习#F-31 MAML 内层：任务内的一步适应\|F-31]] |
> | 2 | $\mathrm{Acc}=\frac{TP+TN}{N}$ | 评价 | [[ƒ10 指标与选择#F-61 准确率与平衡准确率\|F-61]] |

### 1. 设定

疼痛评估：个体差异极大（同一表情在不同人身上含义不同），用群体分类器泛化到新受试者会掉点。做法是**主体级少样本**：每个新受试者只有少量样本，为其单独适配。

### 2. 形式化

受试者 $s$ 的支持集 $\mathcal{S}_s=\{(x_i,y_i)\}_{i=1}^{K}$，目标是

$$
\min_{\theta_s}\;\mathcal{L}\big(f_{\theta_s};\mathcal{S}_s\big),\qquad \theta_s=\theta_0+\Delta_s
$$

$\theta_0$ 为群体模型，$\Delta_s$ 为个体偏移。$K$ 很小时只能用低维 $\Delta_s$（如只调最后一层或加 adapter），否则过拟合。

### 3. 二分类评价

BioVid 二分类（疼痛/无痛）：

$$
\text{Acc}=\frac{TP+TN}{N}
$$

PMED 多为多级疼痛强度，用准确率或 MAE。

### 4. 与小样本框架的对应

这是"**按主体分任务**"的少样本：任务 = 一个受试者，episode = 该受试者的 $K$ 个样本。与标准 $N$-way $K$-shot 的差别是：类别固定（痛/不痛），变化的是**域**（人）。因此它更接近域适应而非类别泛化。

### 5. 为什么主体级有效

个体差异主要体现为特征的**平移/缩放**（基线表情不同），而非语义变化。低维 $\Delta_s$ 恰好能吸收这种一阶差异，同时不破坏群体的判别结构。

> [!warning] 推导的边界
> ① $K$ 极小（个位数）时 $\Delta_s$ 的估计方差主导，需要强正则或分层贝叶斯；② 主体级适配要求测试时有该受试者的标注样本，冷启动场景不适用；③ 上述为按"主体级评估"描述重建，具体网络与损失须回原件核对。
>
> 证据："主体级评估、BioVid 85.75% / PMED 90.47%"取自卡片〔原文〕；形式化为推导〔推断〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 概念：[[个性化模型]] [[医疗健康（领域）]]
- 领域：[[医疗健康（领域）]]
- 同路线：[[10 ACSESS]] [[12 Hebbian Memory Routing]] [[14 SWIFT]] [[16 Federated Seizure]] [[19 PointRFT]] [[23 Less is More]]

## 溯源

源报告：[[2024-2026 小样本学习调研报告#4.1.1 个性化疼痛评估]]
