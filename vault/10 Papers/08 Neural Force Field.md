---
type: paper
title: "Neural Force Field: Few-shot Learning of Generalized Physical Reasoning"
short: "Neural Force Field"
authors: ["Shiqian Li", "Ruihong Shen", "Yaoyu Tao", "Chi Zhang", "Yixin Zhu"]
year: 2025
venue: arXiv
arxiv: "2502.08987"
doi: ""
status: preprint
method_family: "Model-based"
application: ["物理推理"]
tags: [paper, method/model-based]
cssclasses: [paper-card]
key_finding: "极少示例训练即可强泛化到未见物理场景"
source_file: "科研/调研报告论文/2502.08987.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "NODE扩展的连续显式力场表示"
---
# Neural Force Field: Few-shot Learning of Generalized Physical Reasoning

> [!abstract] 一句话结论
> 极少示例训练即可强泛化到未见物理场景

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Shiqian Li / Ruihong Shen / Yaoyu Tao / Chi Zhang / Yixin Zhu |
| 出处 | arXiv · arXiv:2502.08987 · 2025 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | [[物理推理（领域）]] |
| 报告位置 | 3 核心技术演进分析 / 3.3 图结构数据与物理推理 / 3.3.3 物理世界的少样本推理 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2502.08987.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2502.08987.pdf#height=850]]

## 方法要点

**核心方法**：NODE扩展的连续显式力场表示

在物理推理方面，Shiqian Li等人提出了神经力场框架[8]。该框架扩展了神经常微分方程，通过连续显式力场表示来捕捉重力、支撑和碰撞等基本物理概念，仅用少量示例即可实现对未见场景的强泛化能力。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 3 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\frac{d\mathbf{s}}{dt}=\mathbf{f}_\theta(\mathbf{s},t)$ | 神经常微分方程 | [[ƒ08 生成与流#F-47 流 ODE 与欧拉积分\|F-47]] |
> | 2 | $\mathbf{s}(T)=\mathbf{s}(0)+\int_0^T\mathbf{f}\,dt$ | 积分求解 | [[ƒ08 生成与流#F-47 流 ODE 与欧拉积分\|F-47]] |
> | 3 | $\mathbf{f}=\mathbf{g}+\sum\mathbf{f}_{\text{rep}}$ | 物理分解→少样本可学 | [[ƒ08 生成与流#F-47 流 ODE 与欧拉积分\|F-47]] |

### 1. 设定

物理场景推理（重力、支撑、碰撞）。目标是学一个**连续的力场**，从少量轨迹泛化到未见场景。

### 2. 神经常微分方程

状态 $\mathbf{s}$（位置、速度）随时间演化：

$$
\frac{d\mathbf{s}}{dt}=\mathbf{f}_\theta(\mathbf{s},t)
$$

（卡片式 6）$\mathbf{f}_\theta$ 是神经网络，输出即"力/加速度"。

### 3. 积分求解

给定初值，用 ODE 求解器（RK4/自适应步长）前向：

$$
\mathbf{s}(T)=\mathbf{s}(0)+\int_0^T\mathbf{f}_\theta\big(\mathbf{s}(t),t\big)\,dt
$$

这一步可微（伴随法或离散步反传），所以能端到端训练。

### 4. 训练目标

对观测轨迹 $\{(\mathbf{s}_i,t_i)\}$：

$$
\mathcal{L}(\theta)=\sum_i\big\|\mathbf{s}(t_i)-\hat{\mathbf{s}}(t_i)\big\|^2
$$

即"预测轨迹与真实轨迹的差"。因为 $\mathbf{s}(T)$ 是 $\mathbf{f}_\theta$ 的积分，梯度要穿过求解器。

### 5. 为什么少量样本能泛化

显式力场把"物理规律"与"场景参数"解耦：

$$
\mathbf{f}_\theta(\mathbf{s})=\underbrace{\mathbf{g}}_{\text{重力}}+\underbrace{\sum_j\mathbf{f}_{\text{rep}}(\mathbf{s}-\mathbf{s}_j)}_{\text{支撑/碰撞}}+\underbrace{\mathbf{f}_{\text{res}}^\theta(\mathbf{s})}_{\text{残差}}
$$

前三项是**归纳偏置**（已知物理形式），只有残差需要数据学。归纳偏置越强，所需样本越少——这是"少样本泛化"的真正来源，不是网络容量。

> [!warning] 推导的边界
> ① ODE 求解步长与精度直接决定训练稳定性，长时程误差会累积；② 显式力场假设"力只依赖当前状态"，有记忆/滞后的物理过程（摩擦、形变）不满足；③ 上述分解为按"重力、支撑、碰撞等基本概念"描述重建〔推断〕，具体力场形式须核对。
>
> 证据：式 (6) 与"扩展 NODE、连续显式力场、少量示例强泛化"取自卡片〔原文〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 概念：[[神经常微分方程 NODE]] [[物理推理（领域）]]
- 领域：[[物理推理（领域）]]
- 同路线：[[02 FewMMBench]] [[03 FLARE]] [[06 VISION]] [[09 NeuFS]] [[11 Compositional CFSL]] [[24 ICL as Bayesian]] [[25 Meta-Sel]] [[26 FairTPT]]

## 溯源

源报告：[[2024-2026 小样本学习调研报告#3.3.3 物理世界的少样本推理]]
