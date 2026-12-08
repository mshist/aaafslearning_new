---
type: paper
title: "Invisible Clean-Label Backdoor Attacks for Generative Data Augmentation"
short: "Clean-Label Backdoor"
authors: ["Ting Xiang", "Jinhui Zhao", "Changjian Chen", "Zhuo Tang"]
year: 2026
venue: arXiv
arxiv: "2602.03316"
doi: ""
status: preprint
method_family: "Generation-based"
application: []
tags: [paper, method/generation-based]
cssclasses: [paper-card]
key_finding: "攻击成功率平均提升46.43%，干净准确率几乎不降"
source_file: "科研/调研报告论文/2602.03316.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "潜空间扰动的干净标签后门攻击"
---
# Invisible Clean-Label Backdoor Attacks for Generative Data Augmentation

> [!abstract] 一句话结论
> 攻击成功率平均提升46.43%，干净准确率几乎不降

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Ting Xiang / Jinhui Zhao / Changjian Chen / Zhuo Tang |
| 出处 | arXiv · arXiv:2602.03316 · 2026 |
| 技术路线 | [[Generation-based 生成式增强]] |
| 应用领域 | — |
| 报告位置 | 6 挑战与未来展望 / 6.1 当前面临的核心挑战 / 6.1.4 生成式增强的安全风险 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2602.03316.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2602.03316.pdf#height=850]]

## 方法要点

**核心方法**：潜空间扰动的干净标签后门攻击

生成式数据增强虽然能缓解数据稀缺问题，但也引入了新的风险。Ting Xiang等人的研究指出了生成数据可能存在的干净标签后门攻击风险[27]，攻击者可以通过潜空间扰动植入隐蔽的恶意行为，绕过人工检查。实验表明该方法在多个数据集上使攻击成功率平均提升46.43%，且干净准确率几乎不下降，对先进防御方法具有较强鲁棒性。这一安全问题在小样本场景下尤为突出，因为有限的验证数据难以有效检测后门样本。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{z}'=\mathbf{z}+\delta$ | 潜空间扰动 | [[ƒ08 生成与流#F-52 为什么"增强能降方差"（合成样本的数学依据）\|F-52]] |
> | 2 | $\mathrm{ASR}(\rho)\approx1-e^{-c\rho}$ | 投毒比例→成功率 | [[ƒ10 指标与选择#F-65 攻击成功率与干净准确率\|F-65]] |

### 1. 设定

干净标签后门：投毒样本的**标签正确**，但含触发模式，模型学到"触发 → 攻击者指定类"的关联。因为标签对，人工检查与标签校验都发现不了。

### 2. 潜空间扰动

不直接在像素上加补丁（易被察觉），而在生成模型的潜空间加扰动：

$$
\mathbf{z}'=\mathbf{z}+\boldsymbol{\delta},\qquad \mathbf{x}'=G(\mathbf{z}')
$$

$\boldsymbol{\delta}$ 优化为使 $\mathbf{x}'$ 同时满足：

$$
\min_{\boldsymbol\delta}\ \underbrace{\big\|f(\mathbf{x}')-f(\mathbf{x})\big\|^2}_{\text{保持语义（标签仍对）}}\quad\text{s.t.}\quad
\underbrace{f(\mathbf{x}')}_{\text{被投毒模型}}\to y_{\text{target}}
$$

这是双目标：对**人类/干净模型**看起来是原类，对**被投毒模型**触发目标类。

### 3. 投毒比例

后门成功率随投毒比例 $\rho$ 单调上升，干净精度随 $\rho$ 下降。典型权衡：

$$
\text{ASR}(\rho)\approx 1-e^{-c\rho},\qquad \text{CA}(\rho)\approx \text{CA}_0-\kappa\rho
$$

$c$ 由触发模式的可分性决定。卡片报告 ASR 平均 +46.43% 而干净精度几乎不降〔原文〕，说明在同等 $\rho$ 下该方法的 $c$ 更大（触发更易学）。

### 4. 为什么小样本场景更危险

后门检测通常靠"检查训练集中异常样本"或"验证集上触发测试"。$K$ 极小时：

$$
\text{检测功效}\propto\sqrt{n_{\text{val}}}
$$

验证样本少 → 统计检验功效低 → 后门更难被发现。这是"小样本 + 生成式增强"组合的真实风险。

> [!warning] 推导的边界
> ① 上述 $f(\mathbf{x}')$ 的双目标在数学上是多目标优化，实际用加权或分层优化，权重决定"隐蔽性 vs 成功率"；② ASR/CA 的经验式是示意拟合，不是论文给出的公式；③ 该文是**攻击**论文，用于评估防御鲁棒性，不应作为部署手段。
>
> 证据："潜空间扰动的干净标签后门、ASR +46.43%、干净精度几乎不降"取自摘要与要点〔原文〕。

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Generation-based 生成式增强]]
- 概念：[[数据增强]] [[后门攻击]] [[AI 安全]]
- 同路线：[[05 MPA]] [[07 IMPRESS]] [[20 Skeleton GenAug]] [[21 MobileVISTA]] [[22 Accident Anticipation]]

## 溯源

源报告：[[2024-2026 小样本学习调研报告#6.1.4 生成式增强的安全风险]]
