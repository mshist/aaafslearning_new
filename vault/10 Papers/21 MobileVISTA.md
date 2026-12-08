---
type: paper
title: "MobileVISTA: Generative Data Augmentation for Pose Generalization in Mobile Manipulation"
short: "MobileVISTA"
authors: ["Suzannah Wistreich", "Stephen Tian", "Isabella Huang", "Vitor Campagnolo Guizilini", "Sergey Zakharov", "Katherine Liu", "Jiajun Wu"]
year: 2026
venue: arXiv
arxiv: "2610.07511"
doi: ""
status: preprint
method_family: "Generation-based"
application: ["机器人操作"]
tags: [paper, method/generation-based]
cssclasses: [paper-card]
key_finding: "提升对测试时分布外姿态的鲁棒性"
source_file: "科研/调研报告论文/2610.07511.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "姿态扰动数据生成+动作重定向"
---
# MobileVISTA: Generative Data Augmentation for Pose Generalization in Mobile Manipulation

> [!abstract] 一句话结论
> 提升对测试时分布外姿态的鲁棒性

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Suzannah Wistreich / Stephen Tian / Isabella Huang / Vitor Campagnolo Guizilini / Sergey Zakharov / Katherine Liu / Jiajun Wu |
| 出处 | arXiv · arXiv:2610.07511 · 2026 |
| 技术路线 | [[Generation-based 生成式增强]] |
| 应用领域 | [[机器人操作（领域）]] |
| 报告位置 | 4 跨领域应用进展 / 4.4 其他应用场景 / 4.4.2 移动机器人的姿态泛化 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2610.07511.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2610.07511.pdf#height=850]]

## 方法要点

**核心方法**：姿态扰动数据生成+动作重定向

Suzannah Wistreich等人提出的MobileVISTA框架[21]，通过将规范姿态下捕获的演示转换为多样化的姿态扰动训练数据，解决了移动机器人在部署时因姿态微小偏差导致的性能骤降问题。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $R(\tilde o)=\mathbb{E}_{\delta\sim p(\delta)}[\ell]$ | 扰动增广 = 分布鲁棒 | [[ƒ08 生成与流#F-52 为什么"增强能降方差"（合成样本的数学依据）\|F-52]] |
> | 2 | $\min_\pi\sup_P\mathbb{E}_P[\ell]$ | 最坏情况优化 | [[ƒ08 生成与流#F-52 为什么"增强能降方差"（合成样本的数学依据）\|F-52]] |

### 1. 设定

移动机器人模仿学习：演示在**规范姿态**下采集，部署时机器人姿态有微小偏差，导致观测分布偏移、策略失效。

### 2. 姿态扰动生成

设规范姿态为 $\mathbf{q}_0$（关节角/基座位姿），扰动为 $\delta$，生成扰动后的观测：

$$
\tilde{\mathbf{o}}=\mathcal{W}\big(\mathbf{o},\ \mathbf{q}_0\oplus\delta\big),\qquad \delta\sim p(\delta)
$$

$\mathcal{W}$ 是图像/点云的几何变换（重投影），$\oplus$ 为姿态复合。关键是扰动作用在**观测生成过程**上，而非对图像做像素级增强——这样几何一致性保持。

### 3. 动作重定向

同一任务动作在不同姿态下关节角不同，需重定向：

$$
\mathbf{a}'=\mathcal{R}\big(\mathbf{a},\ \mathbf{q}_0\to\mathbf{q}_0\oplus\delta\big)
$$

$\mathcal{R}$ 为逆运动学/坐标变换。

### 4. 训练目标

$$
\min_\pi\;\mathbb{E}_{\mathbf{o}\sim p_{\text{demo}},\ \delta\sim p(\delta)}\Big[\ell\big(\pi(\tilde{\mathbf{o}}),\ \mathbf{a}'\big)\Big]
$$

即在该扰动分布下最小化策略损失。

### 5. 为什么能提鲁棒性

这是**分布鲁棒优化**的直接应用：

$$
\min_\pi\ \sup_{P\in\mathcal{P}}\mathbb{E}_{P}[\ell]\ \ \approx\ \ \min_\pi\ \mathbb{E}_{\delta\sim p(\delta)}\big[\ell(\pi;\tilde{\mathbf{o}})\big]
$$

用扰动分布上的期望替代最坏情形上界。只要真实部署时的姿态偏差落在 $p(\delta)$ 的支撑内，误差就有界——这解释了"对测试时分布外姿态的鲁棒性提升"〔原文〕。

> [!warning] 推导的边界
> ① $p(\delta)$ 的范围决定鲁棒边界，扰动太小无效、太大会破坏语义；② 重定向依赖准确的运动学模型，模型误差会变成标签噪声；③ 上述为按"姿态扰动生成 + 动作重定向"描述重建〔推断〕，具体扰动参数化须核对。
>
> 证据："把规范姿态演示转为姿态扰动训练数据、提升对 OOD 姿态的鲁棒性"取自要点〔原文〕；DRO 等价为通用理论〔通用形式〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Generation-based 生成式增强]]
- 概念：[[数据增强]] [[机器人操作（领域）]]
- 领域：[[机器人操作（领域）]]
- 同路线：[[05 MPA]] [[07 IMPRESS]] [[20 Skeleton GenAug]] [[22 Accident Anticipation]] [[27 Clean-Label Backdoor]]

## 溯源

源报告：[[2024-2026 小样本学习调研报告#4.4.2 移动机器人的姿态泛化]]
