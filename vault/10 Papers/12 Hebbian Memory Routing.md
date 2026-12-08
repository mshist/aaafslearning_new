---
type: paper
title: "Adaptive Hebbian Memory Routing in Vision Transformers for Few-Shot Learning"
short: "Hebbian Memory Routing"
authors: ["Mohammed Yusuf Mujawar", "Noorbakhsh Amiri Golilarz"]
year: 2026
venue: arXiv
arxiv: "2606.24756"
doi: ""
status: preprint
method_family: "Optimization-based"
application: []
tags: [paper, method/optimization-based]
cssclasses: [paper-card]
key_finding: "完全自适应路由达96.94%，推理时间降至14.05 ms"
source_file: "科研/调研报告论文/2606.24756.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "MLP路由器控制赫布记忆贡献与更新"
---
# Adaptive Hebbian Memory Routing in Vision Transformers for Few-Shot Learning

> [!abstract] 一句话结论
> 完全自适应路由达96.94%，推理时间降至14.05 ms

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Mohammed Yusuf Mujawar / Noorbakhsh Amiri Golilarz |
| 出处 | arXiv · arXiv:2606.24756 · 2026 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | — |
| 报告位置 | 3 核心技术演进分析 / 3.5 持续学习与测试时适应 / 3.5.2 自适应赫布记忆路由 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2606.24756.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2606.24756.pdf#height=850]]

## 方法要点

**核心方法**：MLP路由器控制赫布记忆贡献与更新

Mohammed Yusuf Mujawar等人在视觉Transformer中引入了自适应赫布记忆路由[12]。该方法通过轻量级MLP路由器控制赫布记忆的贡献、记忆更新强度以及先前记忆的保留程度，进一步提升了小样本Transformer的表示能力。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{M}_{t+1}=\mathbf{M}_t+\eta\mathbf{x}\mathbf{y}^\top$ | 外积写入记忆 | [[ƒ09 适配与提示#F-60 图聚合与 Hebbian 记忆\|F-60]] |
> | 2 | $\mathbf{M}\mathbf{q}=\sum_s\eta_s\mathbf{x}_s(\mathbf{y}_s^\top\mathbf{q})$ | 内容寻址读出 | [[ƒ09 适配与提示#F-60 图聚合与 Hebbian 记忆\|F-60]] |

### 1. 设定

在 ViT 里插入"赫布记忆"：把键值对以**外积**形式存进矩阵，用路由决定读多少、写多少、留多少。

### 2. 赫布写入

$$
\mathbf{M}_{t+1}=\mathbf{M}_t+\eta_t\,\mathbf{x}_t\otimes\mathbf{y}_t
$$

（卡片式 10）外积 $\mathbf{x}\mathbf{y}^\top$ 是秩 1 更新，即"同时激活的单元之间加强连接"——赫布规则的矩阵形式。展开写：

$$
\mathbf{M}_{t+1}=\sum_{s\le t}\eta_s\,\mathbf{x}_s\mathbf{y}_s^\top
$$

所以记忆矩阵就是历史键值对的和（带衰减权重），**读出**时 $\mathbf{M}\mathbf{q}=\sum_s\eta_s\mathbf{x}_s(\mathbf{y}_s^\top\mathbf{q})$，即按相似度加权检索。

### 3. 路由

$$
\alpha_t=\mathrm{MLP}_\theta\big([\mathbf{x}_t;\mathbf{c}_t]\big)
$$

（卡片式 11）$\mathbf{c}_t$ 为上下文。$\alpha_t$ 分解成三个门：

$$
\mathbf{M}_{t+1}=\underbrace{\rho_t}_{\text{保留}}\odot\mathbf{M}_t+\underbrace{\lambda_t}_{\text{写入}}\odot\big(\mathbf{x}_t\otimes\mathbf{y}_t\big),\qquad
\mathbf{o}_t=\underbrace{\gamma_t}_{\text{读出}}\odot\big(\mathbf{M}_t\mathbf{q}_t\big)
$$

三个门都由 $\alpha_t$ 派生（不同头）。$\rho_t\to1$ 表示保留旧记忆，$\rho_t\to0$ 表示遗忘。

### 4. 为什么这适合少样本

记忆是**非参数**的：新类别只需写入若干键值对，不需要改权重。路由网络学的是"何时写、写多少"，参数量极小。完全自适应路由报告的 96.94% 与 14.05 ms 推理时间〔原文〕，正是"改记忆不改权重"的收益。

### 5. 容量与干扰

$\mathbf{M}$ 的秩最多为写入次数的上界。写多了，不同任务的键值对在同一矩阵里叠加，产生**串扰**：

$$
\mathbf{M}\mathbf{q}=\sum_s \eta_s\mathbf{x}_s(\mathbf{y}_s^\top\mathbf{q})
$$

若 $\mathbf{x}_s$ 之间不正交，$\mathbf{y}_s^\top\mathbf{q}$ 会对无关的 $s$ 也有非零权重。$\rho_t$ 的遗忘机制就是压这个干扰。

> [!warning] 推导的边界
> ① 外积写入是秩 1 的，容量随写入线性增长但串扰也线性增长；② 门控全由 MLP 学，训练不稳时容易塌缩成"全写"或"全不写"；③ 上述三门的分解为按"控制贡献/更新强度/保留程度"描述重建〔推断〕，具体门数须回原件核对。
>
> 证据：式 (10)(11) 与"MLP 路由器控制贡献、更新强度、保留程度"取自卡片〔原文〕；串扰分析为推导〔推断〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 概念：[[赫布学习 Hebbian Learning]] [[Vision Transformer]] [[持续学习]]
- 同路线：[[10 ACSESS]] [[14 SWIFT]] [[15 Pain Assessment]] [[16 Federated Seizure]] [[19 PointRFT]] [[23 Less is More]]
## 报告中的其他提及

- 持续小样本学习面临的核心挑战是如何在学习新任务的同时避免对旧任务的遗忘。Mohammed Yusuf Mujawar等人引入的自适应赫布记忆路由[12]提供了新的解决方案。未来研究可以进一步探索动态记忆架构、任务无关的表示学习等方向，以实现更稳健的持续小样本学习系统。


## 溯源

源报告：[[2024-2026 小样本学习调研报告#3.5.2 自适应赫布记忆路由]]
