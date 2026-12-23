---
type: paper
title: "Prune-FSL: Pruning-Based Lightweight Few-Shot Learning for Plant Disease Identification"
short: "Prune-FSL"
authors: ["Wenbo Yan", "Quan Feng", "Sen Yang", "Jianhua Zhang", "Wanxia Yang"]
year: 2024
venue: "Agronomy 2024"
arxiv: ""
doi: "10.3390/agronomy14091878"
status: published
method_family: "Metric-based"
application: []
tags: [paper, import, inbox, 少样本学习 Few-Shot Learning, 模型压缩, 轻量化模型, 农业视觉]
cssclasses: [paper-card]
key_finding: "在度量式元学习框架上按 BN 缩放系数剪除 80% 参数，5-way 1-shot/5-shot 从 82.47%/92.27% 降到 77.97%/90.70%。"
core_method: "以 DeepEMD 度量元学习训练作物病害模型，用 BN γ 系数做通道剪枝，并比较稀疏预训练后剪枝与元学习后剪枝两种策略。"
read_status: "未读"
source_file: "收件箱/07_Prune-FSL_Agronomy_2024.pdf"
import_batch: "2026-12-17 13:21"
text_chars: 56319
created: 2026-12-17
---

# Prune-FSL: Pruning-Based Lightweight Few-Shot Learning for Plant Disease Identification

> [!abstract] 一句话结论
> 为把作物病害少样本识别模型部署到边缘设备，Prune-FSL 在度量式元学习框架（DeepEMD + ResNet12）上用 BN 层 γ 系数做通道剪枝，80% 参数削减后 MACs 从 3.52 G 降到 0.14 G，PlantVillage 5-way 1-shot 77.97%、5-shot 90.70%，作者报告其优于 ShuffleNet 等五种主流轻量网络。

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Wenbo Yan / Quan Feng / Sen Yang / Jianhua Zhang / Wanxia Yang |
| 出处 | Agronomy 2024, 14, 1878 · 2024 |
| 技术路线 | [[Metric-based 度量学习]] |
| 应用领域 | — |
| 代码 | — |
| 原件 | [[_attachments/收件箱/07_Prune-FSL_Agronomy_2024.pdf\|打开原件]] |
| 全文 | [[084 Prune-FSL Pruning-Based Lightweight]] |
| 来源 | 收件箱/07_Prune-FSL_Agronomy_2024.pdf |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/收件箱/07_Prune-FSL_Agronomy_2024.pdf#height=850]]

## 方法要点

- 问题：作物病害标注样本难收集，少样本模型本身参数量大（ResNet12 级），难以部署到边缘设备。
- 做法：用 DeepEMD 度量式元学习框架构建病害少样本识别模型（ResNet12 骨干），在 PlantVillage 19 训练类 / 10 验证类 / 9 测试类划分上训练。
- 关键设计：采用 network slimming 通道剪枝——在训练中对 BN 层缩放系数 γ 施加 L1 稀疏正则，按 γ 大小对通道排序并剪枝；设计「稀疏预训练后剪枝再元训练」与「元学习后剪枝」两种策略并对比。
- 代价：80% 剪枝率下参数量降为 0.49 M、MACs 0.14 G，但 1-shot / 5-shot 相比未剪枝 ResNet12 分别掉 4.50 / 1.57 个百分点（表 2）。

> 依据：摘要〔原文〕、第 3 节；未逐段精读，细节以原件为准。

## 关键实验

| 骨干 | 设置 | 数据集 | 结果 | 出处 |
| :-- | :-- | :-- | --: | :-- |
| ResNet12 + DeepEMD | 5-way 1-shot / 5-shot | PlantVillage | 原模型 82.47% / 92.27%（12.42 M 参数、3.52 G MACs） | 表 2 |
| Prune-FSL（剪 80%） | 5-way 1-shot / 5-shot | PlantVillage | 77.97% / 90.70%（0.49 M 参数、0.14 G MACs） | 表 2 |
| Prune-FSL（剪 80%，阶段标注 A） | 5-way 1-shot / 5-shot | PlantVillage | A 77.97% / 90.70%；表 3 同时列出的 B 在 80% 剪枝下为 55.53% / 65.77% | 表 3 |
| 轻量网络对比 | 5-way 1-shot / 5-shot | PlantVillage | ShuffleNetV2 73.60% / 87.70%；MobileNetV2 72.67% / 85.90%；DenseNet40 79.63% / 94.40% | 表 5 |
| Prune-FSL | 5 折交叉验证 | PlantVillage | 77.17% / 88.86% | 第 3.5 节 / 表 4 |

## 局限性

> [!warning] 失效边界（〔原文〕= 作者自己承认；〔数据〕= 从表或图读出；〔推断〕= 据机制判断）
> **1. 剪枝带来明确的精度损失〔数据〕**
> 80% 剪枝后 1-shot 从 82.47% 降到 77.97%、5-shot 从 92.27% 降到 90.70%（表 2）；作者也在摘要/正文承认精度会随剪枝率上升而下降。
>
> **2. 并非对所有轻量网络都占优〔数据〕**
> 摘要求称优于五种主流轻量网络，但表 5 中 DenseNet40 为 79.63% / 94.40%，两项均高于 Prune-FSL 的 77.97% / 90.70%（仅以约 0.61 M 参数实现）。卡片按表 5 记录，原文结论与表格存在张力。
>
> **3. 仅验证单一病害、单一数据集〔原文〕**
> 第 4.1 节承认实验建立在「单图像单一病害」假设上，未覆盖田间多病害共存、病害严重度变化、天气与光照扰动、不同作物跨域等场景。
>
> **4. 策略 A/B 命名在正文与结论中不一致〔数据〕**
> 第 3.3 节与结论对「预训练后剪枝 / 元学习后剪枝」的 A、B 命名表述前后不一致；表 3 显示 A 远优于 B（77.97/90.70 vs 55.53/65.77），本卡按表 3 列数，具体对应关系待核原件。

## 摘要（原文）

The high performance of deep learning networks relies on large datasets and powerful computational resources. However, collecting enough diseased training samples is a daunting challenge. In addition, existing few-shot learning models tend to suffer from large size, which makes their deployment on edge devices difficult. To address these issues, this study proposes a pruning-based lightweight few-shot learning (Prune-FSL) approach, which aims to utilize a very small number of labeled samples to identify unknown classes of crop diseases and achieve lightweighting of the model. First, the disease few-shot learning model was built through a metric-based meta-learning framework to address the problem of sample scarcity. Second, a slimming pruning method was used to trim the network channels by the γ coefficients of the BN layer to achieve efficient network compression. Finally, a meta-learning pruning strategy was designed to enhance the generalization ability of the model. The experimental results show that with 80% parameter reduction, the Prune-FSL method reduces the Macs computation from 3.52 G to 0.14 G, and the model achieved an accuracy of 77.97% and 90.70% in 5-way 1-shot and 5-way 5-shot, respectively. The performance of the pruned model was also compared with other representative lightweight models, yielding a result that outperforms those of five mainstream lightweight networks, such as Shufflenet. It also achieves ResNet-18 model performance with one-fifth the number of parameters. In addition, this study demonstrated that pruning after sparse pre-training was superior to the strategy of pruning after meta-learning, and this advantage becomes more significant as the network parameters are reduced. In addition, the experiments also showed that the performance of the model decreases as the number of ways increases and increases as the number of shots increases. Overall, this study presents a few-shot learning method for crop disease recognition for edge devices. The method not only has a lower number of parameters and higher performance but also outperforms existing related studies. It provides a feasible technical route for future small-sample disease recognition under edge device conditions.

## 关键词（原文）

meta-learning; metric learning; plant protection; crop disease recognition; deep learning

## 我的笔记

> 读完在这写：它固定了什么变量、换了什么变量；能不能借到我的课题里。

## 关联

- 技术路线：[[Metric-based 度量学习]]
- 同路线：[[086 Revisiting Prototypical Network for Cross]]、[[088 A Novel Lightweight Multi-Scale Branching]]、[[081 Accepted 2 July 2025 Published online 31]]
- 对比：[[083 Lightweight CNN–Transformer Hybrid Network]]、[[085 Enhancing Few-Shot Learning in Lightweight]]、[[088 A Novel Lightweight Multi-Scale Branching]]
- 背景：[[030 基于度量的小样本分类方法研究综述]]
- 导入批次：[[收件箱导入记录]]

## 溯源

- 原路径：`收件箱/07_Prune-FSL_Agronomy_2024.pdf`
- 归档：`_attachments/收件箱/07_Prune-FSL_Agronomy_2024.pdf`
- 全文抽取：[[084 Prune-FSL Pruning-Based Lightweight]]（56319 字）
- 本卡正文由 AI 通读全文镜像后填写，数字未逐表人工核对。