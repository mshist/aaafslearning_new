---
type: paper
title: "AgriFewNet—A Lightweight RGB Few-Shot Learning Model for Efficient Plant Disease Classification"
short: "AgriFewNet"
authors: ["Tina Babu", "Rekha R. Nair", "Balamurugan Balusamy", "Wee How Khoh", "Jashila Nair"]
year: 2025
venue: "Applied Sciences 2025"
arxiv: ""
doi: "10.3390/app152312787"
status: published
method_family: "Optimization-based"
application: []
tags: [paper, import, inbox, 少样本学习 Few-Shot Learning, 元学习 Meta-Learning, 轻量化模型, 农业视觉]
cssclasses: [paper-card]
key_finding: "用层级注意力 ResNet-18、MAML 与原型分类器做纯 RGB 病害识别，1/5/10-shot 达 87.3% / 94.8% / 97.1%。"
core_method: "以双空间/通道注意力的 ResNet-18 提取 RGB 特征，结合 MAML 元学习与原型分类器做少样本适配。"
read_status: "未读"
source_file: "收件箱/04_AgriFewNet_Applied_Sciences_2025.pdf"
import_batch: "2026-12-17 13:21"
text_chars: 80072
created: 2026-12-17
---

# AgriFewNet—A Lightweight RGB Few-Shot Learning Model for Efficient Plant Disease Classification

> [!abstract] 一句话结论
> 面向田间病害标签稀缺场景，提出仅用 RGB 图像的 AgriFewNet（层级注意力 ResNet-18 + MAML 元学习 + 原型分类），在 PlantVillage / New PlantVillage 上 1-shot 87.3%、5-shot 94.8%、10-shot 97.1%，参数量 11.2 M、单图推理 8.7 ms。

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Tina Babu / Rekha R. Nair / Balamurugan Balusamy / Wee How Khoh / Jashila Nair |
| 出处 | Applied Sciences 2025, 15(23):12787 · 2025 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | — |
| 代码 | — |
| 原件 | [[_attachments/收件箱/04_AgriFewNet_Applied_Sciences_2025.pdf\|打开原件]] |
| 全文 | [[082 AgriFewNet—A Lightweight RGB Few-Shot]] |
| 来源 | 收件箱/04_AgriFewNet_Applied_Sciences_2025.pdf |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/收件箱/04_AgriFewNet_Applied_Sciences_2025.pdf#height=850]]

## 方法要点

- 问题：作物病害长尾/罕见病样本少，跨作物与跨区域迁移差，且多数模型计算重，难以落到手机、无人机等设备。
- 做法：以 ResNet-18 为骨干，叠加空间与通道双层注意力（hierarchical attention）提取 RGB 判别特征；用 MAML 做回合式元训练以快速适配新病害类，并以原型分类器给出类别判别。
- 关键设计：只用 RGB 单模态（不依赖高光谱/热成像），针对元训练设计 10,000 个 episode，论文称训练约 8,000 episode 后损失稳定在 0.02 左右。
- 代价：模型 11.2 M 参数，比 Prototypical Networks 的 10.9 M 略大（表 1），轻量化主要相对 23–25 M 的微调/迁移基线。

> 依据：摘要〔原文〕、第 2–3 节、表 1；未逐段精读，细节以原件为准。

## 关键实验

| 骨干 | 设置 | 数据集 | 结果 | 出处 |
| :-- | :-- | :-- | --: | :-- |
| 注意力 ResNet-18 + MAML + 原型 | 1/5/10-shot | PlantVillage / New PlantVillage | 87.3 ± 1.2% / 94.8 ± 0.8% / 97.1 ± 0.6% | 表 1 |
| AgriFewNet vs 基线 | 1/5/10-shot | 同表 | Prototypical Networks 81.6 / 90.7 / 94.8；MAML 79.4 / 89.2 / 93.5 | 表 1 |
| AgriFewNet | 效率 | — | 11.2 M 参数，8.7 ms/图（ProtoNet 10.9 M、9.4 ms） | 表 1 |
| AgriFewNet | 跨域少样本适配 | 番茄 → 马铃薯 | 89.4 ± 1.5%，42 ± 8 梯度步 | 表 2 |
| AgriFewNet | 支持样本数扩展 | PlantVillage | 15-shot 98.2%、20-shot 98.5% | 第 3.1.2 节 |

## 局限性

> [!warning] 失效边界（〔原文〕= 作者自己承认；〔数据〕= 从表或图读出；〔推断〕= 据机制判断）
> **1. 只在受控数据集上验证，田间稳健性未证实〔原文〕**
> 第 4.1 节承认模型主要在受控数据集上测试，在光照变化、复杂背景、遮挡与传感器噪声下的表现尚未确认。
>
> **2. 极端域偏移与新作物可能掉点〔原文〕**
> 第 4.1 节指出元学习虽提升适应性，但在极端域偏移或完全未见过的作物品种上性能仍可能下降；作者还称若部署到极低功耗设备需进一步优化。
>
> **3. 同表基线并非严格公平的轻量化对照〔数据〕**
> 表 1 中 AgriFewNet 为 11.2 M 参数、8.7 ms，参数量略高于 Prototypical Networks 的 10.9 M；精度提升同时来自注意力骨干、MAML 与原型三部分，表 1 未把三者拆开消融。
>
> **4. 推理时延的测量条件未说明〔推断〕**
> 表 1 只给 8.7 ms 单图时延，未交代 GPU/CPU 型号与批大小；若换到边缘设备，该数字不能直接外推。

## 摘要（原文）

The rapid growth of artificial intelligence (AI) has enabled efficient crop disease detection even in data-scarce agricultural settings. This study proposes AgriFewNet, a few-shot learning framework designed to improve classification accuracy using RGB imagery captured from publicly available datasets. The objective is to enable fast model adaptation to new disease classes using minimal labeled samples while maintaining high reliability in real-world conditions. AgriFewNet employs a hierarchical attention-enhanced ResNet-18 backbone incorporating dual spatial and channel attention to extract discriminative RGB features. A Model-Agnostic Meta-Learning (MAML) approach facilitates quick generalization to previously unexplored illness categories, while a prototype-based classifier guarantees compact representation learning. Using only RGB images, experiments on the PlantVillage and New PlantVillage datasets produced accuracies of 87.3% (1-shot), 94.8% (5-shot), and 97.1% (10-shot), surpassing leading few-shot baselines by as much as 7.9%. The findings show that AgriFewNet offers a resource-efficient and scalable method for intelligent crop monitoring, enhancing food security and precision agriculture.

## 关键词（原文）

meta-learning; prototype-based classification; attention mechanisms; image-based plant diagnostics; few-shot adaptation; agricultural decision support; lightweight deep networks

## 我的笔记

> 读完在这写：它固定了什么变量、换了什么变量；能不能借到我的课题里。

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 同路线：[[072 Model-Agnostic Meta-Learning for Fast Ad]]、[[085 Enhancing Few-Shot Learning in Lightweight]]
- 对比：[[081 Accepted 2 July 2025 Published online 31]]、[[084 Prune-FSL Pruning-Based Lightweight]]、[[086 Revisiting Prototypical Network for Cross]]
- 背景：[[031 基于深度元学习的小样本图像分类研究综述]]
- 导入批次：[[收件箱导入记录]]

## 溯源

- 原路径：`收件箱/04_AgriFewNet_Applied_Sciences_2025.pdf`
- 归档：`_attachments/收件箱/04_AgriFewNet_Applied_Sciences_2025.pdf`
- 全文抽取：[[082 AgriFewNet—A Lightweight RGB Few-Shot]]（80072 字）
- 本卡正文由 AI 通读全文镜像后填写，数字未逐表人工核对。