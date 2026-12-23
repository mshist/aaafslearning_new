---
type: paper
title: "Enhancing Few-Shot Learning in Lightweight Models via Dual-Faceted Knowledge Distillation"
short: "Dual-Faceted KD"
authors: ["Bojun Zhou", "Tianyu Cheng", "Jiahao Zhao", "Chunkai Yan", "Ling Jiang", "Xinsong Zhang", "Juping Gu"]
year: 2024
venue: "Sensors 2024"
arxiv: ""
doi: "10.3390/s24061815"
status: published
method_family: "Optimization-based"
application: []
tags: [paper, import, inbox, 少样本学习 Few-Shot Learning, 知识蒸馏 KD, 轻量化模型]
cssclasses: [paper-card]
key_finding: "用输出 + 中间特征双重蒸馏（含特征误差分布校准）训练轻量 Conv4，MiniImageNet 5-way 1-shot/5-shot 从 53.36%/70.51% 升到 57.99%/73.30%。"
core_method: "以 ResNet12 为教师，对学生 Conv4 同时做基类输出 KL 蒸馏和经 Tukey 幂阶梯校准的特征 MSE 蒸馏，测试时用支持集训练逻辑回归分类器。"
read_status: "未读"
source_file: "收件箱/08_Dual-Faceted_KD_Lightweight_FSL_Sensors_2024.pdf"
import_batch: "2026-12-17 13:21"
text_chars: 62101
created: 2026-12-17
---

# Enhancing Few-Shot Learning in Lightweight Models via Dual-Faceted Knowledge Distillation

> [!abstract] 一句话结论
> 针对轻量模型（Conv4）在少样本分类上远弱于大模型（ResNet12）的问题，提出 Dual-Faceted 知识蒸馏：既蒸馏基类输出分布，又蒸馏经误差分布校准的中间特征，三数据集 5-way 1-shot/5-shot 全面超过原 Conv4 与当时的轻量 SOTA，如 MiniImageNet 57.99%/73.30%、CUB 69.92%/85.27%。

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Bojun Zhou / Tianyu Cheng / Jiahao Zhao / Chunkai Yan / Ling Jiang / Xinsong Zhang / Juping Gu |
| 出处 | Sensors 2024, 24, 1815 · 2024 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | — |
| 代码 | — |
| 原件 | [[_attachments/收件箱/08_Dual-Faceted_KD_Lightweight_FSL_Sensors_2024.pdf\|打开原件]] |
| 全文 | [[085 Enhancing Few-Shot Learning in Lightweight]] |
| 来源 | 收件箱/08_Dual-Faceted_KD_Lightweight_FSL_Sensors_2024.pdf |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/收件箱/08_Dual-Faceted_KD_Lightweight_FSL_Sensors_2024.pdf#height=850]]

## 方法要点

- 问题：算力/存储受限场景需要轻量骨干（Conv4），但 Conv4 在少样本分类上明显弱于 ResNet12 这类大模型；直接训练轻量模型又易过拟合。
- 做法：三阶段——① ResNet12 教师在 base 类上用交叉熵 + 旋转自监督训练；② 双面蒸馏到 Conv4-64 学生；③ 去掉分类器、固定特征提取器，在 novel 类支持集特征上训练逻辑回归分类器。
- 关键设计一（输出蒸馏）：学生/教师的基类 softmax 输出做带温度 τ 的 KL 散度（τ=0.25），只对齐基类标签分布。
- 关键设计二（特征蒸馏 + 误差校准）：教师与学生特征维度不同，加线性匹配层 P 后算 MSE；因特征误差实际非高斯，先用 Tukey Ladder of Powers（β 参数）校准误差分布再算 MSE（β 最优取 0.8）。
- 总损失与设置：$L_s = L_{CE} + \alpha_1 L_{KL} + \alpha_2 L_F$；MiniImageNet 最优 α1=0.3、α2=0.5，CIFAR-FS/CUB 均取 0.5；5-way、每类 15 query、2000 子任务测试。

> 依据：摘要〔原文〕、第 3–4 节、表 1–4；未逐段精读，细节以原件为准。

## 关键实验

| 骨干 | 设置 | 数据集 | 结果 | 出处 |
| :-- | :-- | :-- | --: | :-- |
| ResNet12 教师 → Conv4-64 学生 | 5-way 1-shot / 5-shot | MiniImageNet | 基线 Conv4-64 53.36% / 70.51% → 57.99% / 73.30% | 表 1 |
| 同上 | 5-way 1-shot / 5-shot | CIFAR-FS | 基线 63.83% / 78.14% → 67.02% / 80.98% | 表 1 |
| 同上 | 5-way 1-shot / 5-shot | CUB | 基线 64.77% / 79.17% → 69.92% / 85.27% | 表 1 |
| 特征误差校准消融 | 5-way 1-shot / 5-shot | MiniImageNet | KD-Plain 57.01% / 72.69% → KD-Improved 57.99% / 73.30% | 表 2 |
| Conv4-64 对比轻量 SOTA | 5-way 1-shot / 5-shot | MiniImageNet | 本文 57.99% / 73.30%；HGNN 55.63% / 72.48%；CGCS 55.53% / 72.12% | 表 4 |

## 局限性

> [!warning] 失效边界（〔原文〕= 作者自己承认；〔数据〕= 从表或图读出；〔推断〕= 据机制判断）
> **1. 提升幅度随数据集波动〔数据〕**
> 相对 Conv4 基线，1-shot 提升在 MiniImageNet 为 +4.63、CIFAR-FS 为 +3.19、CUB 为 +5.15 个百分点（表 1）；CIFAR-FS 的收益最小，论文未解释原因。
>
> **2. 测试阶段仍依赖支持集逻辑回归，不是完全免适配〔推断〕**
> 第 3 阶段固定特征后在 novel 支持集上训练逻辑回归；若支持样本极少或噪声较大，该分类器本身可能不稳，且论文没有报告只用原型分类的对照。
>
> **3. 未报告轻量化关键指标〔推断〕**
> 论文以 Conv4-64 为轻量学生，但正文与表格未给参数量、FLOPs、内存或端侧时延，也未与 ResNet12 教师的推理成本对照；若用于资源受限设备评估，需要补测。
>
> **4. 教师与蒸馏超参需按数据集调〔数据〕**
> MiniImageNet 取 α1=0.3、α2=0.5，而 CIFAR-FS/CUB 取 0.5/0.5，β 取 0.8（第 4 节消融）；超参随数据集变化，跨域迁移时需重新搜索。

## 摘要（原文）

In recent computer vision research, the pursuit of improved classification performance often leads to the adoption of complex, large-scale models. However, the actual deployment of such extensive models poses significant challenges in environments constrained by limited computing power and storage capacity. Consequently, this study is dedicated to addressing these challenges by focusing on innovative methods that enhance the classification performance of lightweight models. We propose a novel method to compress the knowledge learned by a large model into a lightweight one so that the latter can also achieve good performance in few-shot classification tasks. Specifically, we propose a dual-faceted knowledge distillation strategy that combines output-based and intermediate feature-based methods. The output-based method concentrates on distilling knowledge related to base class labels, while the intermediate feature-based approach, augmented by feature error distribution calibration, tackles the potential non-Gaussian nature of feature deviations, thereby boosting the effectiveness of knowledge transfer. Experiments conducted on MiniImageNet, CIFAR-FS, and CUB datasets demonstrate the superior performance of our method over state-of-the-art lightweight models, particularly in five-way one-shot and five-way five-shot tasks.

## 关键词（原文）

few-shot classification; knowledge distillation; model compression; distribution calibration

## 我的笔记

> 读完在这写：它固定了什么变量、换了什么变量；能不能借到我的课题里。

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 同路线：[[082 AgriFewNet—A Lightweight RGB Few-Shot]]、[[087 Does Combining Parameter-efficient Modules]]
- 对比：[[081 Accepted 2 July 2025 Published online 31]]、[[083 Lightweight CNN–Transformer Hybrid Network]]、[[084 Prune-FSL Pruning-Based Lightweight]]
- 背景：[[074 A CLOSER LOOK AT FEW-SHOT CLASSIFICATION]]、[[031 基于深度元学习的小样本图像分类研究综述]]
- 导入批次：[[收件箱导入记录]]

## 溯源

- 原路径：`收件箱/08_Dual-Faceted_KD_Lightweight_FSL_Sensors_2024.pdf`
- 归档：`_attachments/收件箱/08_Dual-Faceted_KD_Lightweight_FSL_Sensors_2024.pdf`
- 全文抽取：[[085 Enhancing Few-Shot Learning in Lightweight]]（62101 字）
- 本卡正文由 AI 通读全文镜像后填写，数字未逐表人工核对。