---
type: paper
title: "Learning to Learn Task-Adaptive Hyperparameters for Few-Shot Learning"
short: "ALFA"
authors: ["Sungyong Baik", "Myungsub Choi", "Janghoon Choi", "Heewon Kim", "Kyoung Mu Lee"]
year: 2024
venue: "IEEE TPAMI 2024, 46(3): 1441-1454"
arxiv: "2011.00209"
doi: ""
status: published
method_family: "Optimization-based"
application: []
tags: [paper, method/optimization-based, 元学习, MAML, 超参数]
cssclasses: [paper-card]
key_finding: "小元网络按任务按步生成学习率与权重衰减，随机初始化加ALFA在多数设置下即可超越MAML"
source_file: "科研/调研报告论文/2011.00209.pdf"
created: 2026-12-06
evidence_tier: primary-verified
read_status: "未读"
core_method: "元网络gφ依据当前梯度与权重逐元素生成α和β，只训更新规则不训初始权重"
version_note: "库内PDF为NeurIPS 2020版《Meta-Learning with Adaptive Hyperparameters》；TPAMI 2024为期刊扩展版，新增跨域分类、回归、视觉跟踪、视频插帧"
---
# Learning to Learn Task-Adaptive Hyperparameters for Few-Shot Learning（ALFA）

> [!abstract] 一句话结论
> 小元网络按任务按步生成学习率与权重衰减，随机初始化加 ALFA 在多数设置下即可超越 MAML。

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Sungyong Baik / Myungsub Choi / Janghoon Choi / Heewon Kim / Kyoung Mu Lee |
| 单位 | 首尔大学 ASRI，电气与信息工程系 |
| 出处 | IEEE TPAMI 2024, 46(3): 1441–1454（前身：NeurIPS 2020） |
| 技术路线 | [[Optimization-based 优化基础]] |
| 代码 | https://github.com/baiksung/ALFA |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2011.00209.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2011.00209.pdf#height=850]]

## 版本说明

库内 PDF 是 **NeurIPS 2020 原始版**（arXiv:2011.00209，方法主体一致、免费可取）；**TPAMI 2024 期刊扩展版**需 IEEE 订阅，新增跨域分类、回归、视觉跟踪、视频插帧四类任务。引用页码与新增实验时以 TPAMI 为准。

## 三句话复述

1. **动机**：MAML 系工作都在找更好的初始化，但测试任务与训练任务差得远时初始化再好也没用；被忽视的另一半是内循环怎么更新。
2. **方法**：给内循环更新加上可学习的学习率 α 与权重衰减 β，由小元网络 gφ 依据“当前梯度 + 当前权重”按任务、按步、逐元素生成；θ 完全冻结，只训 gφ，所以可从随机初始化出发。
3. **结果**：4-CONV 上随机初始化 + ALFA 已超过 MAML（miniImageNet 1-shot 51.61 vs 48.70）；ALFA + MAML 在 ResNet-12 上 miniImageNet 5-shot 77.96、TieredImageNet 5-shot 82.48。

## 方法要点

- 加 L2 正则后内循环更新自然变成：$\theta_{i,j+1}=\beta_{i,j}\odot\theta_{i,j}-\alpha_{i,j}\odot\nabla\mathcal L(\theta_{i,j})$。
- 超参不是标量，而是与 θ、∇L 同维度的张量：$(\alpha_{i,j},\beta_{i,j})=g_\phi(\tau_{i,j})$，$\tau_{i,j}=[\nabla\mathcal L,\theta]$。
- 只在 outer loop 用 query 损失更新 φ；θ 不更新，因此能与任意初始化（随机 / MAML / L2F）叠加。
- 适应强度可调：α、β 可整体共享、按步共享或逐层逐元素生成（Table 6）。

## 关键实验

| 骨干 | 设置 | mini 1-shot | mini 5-shot | tiered 1-shot | tiered 5-shot |
| :-- | :-- | --: | --: | --: | --: |
| 4-CONV | 随机初始化 | 24.85 | 31.09 | 26.55 | 33.82 |
| 4-CONV | **ALFA + 随机初始化** | **51.61** | **70.00** | **53.32** | **71.97** |
| 4-CONV | MAML | 48.70 | 63.11 | 49.06 | 67.48 |
| ResNet-12 | MAML | 58.37 | 69.76 | 58.58 | 71.24 |
| ResNet-12 | **ALFA + MAML** | **59.74** | **77.96** | **64.62** | **82.48** |

> [!warning] “随机初始化 + ALFA > MAML”的边界
> 4-CONV 的 1-shot / 5-shot、ResNet-12 的 5-shot 成立；但 **ResNet-12 + 1-shot 为 56.86，低于 MAML 的 58.37**，不成立。准确说法：ALFA 让随机初始化在多数设置下追平甚至反超 MAML，但在更强骨干 + 1-shot 下仍需 MAML 初始化打底。

## 局限

- gφ 为每步每参数生成 α/β，显存与计算比 MAML 更重（内循环多一次前向）。
- 只在标准元学习基准上验证，与“预训练 + 提示/适配器”路线没有交叉对比——本身就是可做的题目。
- 跨域、回归、跟踪、插帧的通用性证据到 TPAMI 扩展版才补齐，NeurIPS 版当时不完整。

## 精读路线

1. Figure 2（SGD 更新 vs ALFA 更新）。
2. 3.2 Eq.3 → Eq.4 推导（为什么加 L2 就自然出现 β），全篇最漂亮的一步。
3. Table 1（四种初始化 × 两骨干）+ Table 6（适应强度消融）。
4. 有余力看 Table 2 跨域、Table 3 Meta-Dataset——TPAMI 扩写的主战场。

## 我的笔记

> 读完在这写：它固定了什么变量、换了什么变量；能不能借到我的课题里。

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 概念：[[元学习]] [[指令优化]]
- 同路线：[[072 Model-Agnostic Meta-Learning for Fast Ad]]

## 溯源

- 原件与数字均来自 NeurIPS 2020 官方 proceedings；TPAMI 卷期信息见 IEEE Computer Society，frontmatter 标 `evidence_tier: primary-verified`。
