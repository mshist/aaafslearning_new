---
type: paper
title: "A lightweight few-shot learning model for crop pest and disease identification"
short: "LitePlantProto"
authors: ["Linsen Wei", "Jingjun Tang", "Jinxiu Chen", "Carine Pierrette Mukamakuza", "Defu Zhang", "Tong Zhang"]
year: 2025
venue: "Artificial Intelligence Review 2025"
arxiv: ""
doi: "10.1007/s10462-025-11323-6"
status: published
method_family: "Metric-based"
application: []
tags: [paper, import, inbox, 少样本学习 Few-Shot Learning, 轻量化模型, 细粒度视觉识别, 农业视觉]
cssclasses: [paper-card]
key_finding: "用 ShuffleNetV2 + 跨尺度特征融合与轻量注意力做原型网络，多作物病害少样本识别较 SOTA 最高提升 4.03%。"
core_method: "以 ImageNet 预训练的 ShuffleNetV2 为骨干，叠加 CSASFF 跨尺度自适应空间融合与 LEAM 轻量注意力，再用原型网络欧氏距离分类。"
read_status: "未读"
source_file: "收件箱/03_Lightweight_FSL_Crop_Pest_Disease_AI_Review_2025.pdf"
import_batch: "2026-12-17 13:21"
text_chars: 68445
created: 2026-12-17
---

# A lightweight few-shot learning model for crop pest and disease identification

> [!abstract] 一句话结论
> 针对作物病虫害少样本识别中特征判别性不足与模型过重的问题，提出 LitePlantProto（ShuffleNetV2 骨干 + CSASFF 跨尺度融合 + LEAM 轻量注意力 + 原型分类），在 PlantVillage 10-shot 比 SOTA 平均高 0.41%，PlantDoc 5-shot/10-shot 高 4.03%/2.47%，IP102 平均高 1.46%。

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Linsen Wei / Jingjun Tang / Jinxiu Chen / Carine Pierrette Mukamakuza / Defu Zhang / Tong Zhang |
| 出处 | Artificial Intelligence Review 2025, 58:329 · 2025 |
| 技术路线 | [[Metric-based 度量学习]] |
| 应用领域 | — |
| 代码 | — |
| 原件 | [[_attachments/收件箱/03_Lightweight_FSL_Crop_Pest_Disease_AI_Review_2025.pdf\|打开原件]] |
| 全文 | [[081 Accepted 2 July 2025 Published online 31]] |
| 来源 | 收件箱/03_Lightweight_FSL_Crop_Pest_Disease_AI_Review_2025.pdf |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/收件箱/03_Lightweight_FSL_Crop_Pest_Disease_AI_Review_2025.pdf#height=850]]

## 方法要点

- 问题：农业病害样本稀缺，且现有度量式少样本方法忽略细粒度特征的判别性；复杂注意力模块又会抬高参数量与计算量。
- 做法：以 ImageNet 预训练的 ShuffleNetV2 为骨干，迁移初始化后在 5-way K-shot（K=5/10/20，输入 84×84）回合上训练原型网络，支持集特征均值作原型、欧氏距离度量、交叉熵损失。
- 关键设计一（CSASFF）：对网络三个尺度特征做通道/空间对齐（上采样用 1×1 卷积 + 插值，下采样用步长 2 的 3×3 卷积），用 Softmax 学逐像素融合权重再加权求和，并只输出单层融合特征。
- 关键设计二（LEAM）：DBCAM 用 GAP 与 GMP 双分支、共享 1D 卷积（自适应核 k）替代 MLP 做通道注意力；ESAM 把 GAP 后向量与特征拼接，用 1×1 深度卷积压缩为单通道空间权重图。
- 代价：三项模块合计使基线 3,342,052 参数 / 172.96 M FLOPs 增至 4,157,500 参数 / 267.90 M FLOPs，其中 CSASFF 是主要增量（表 12）。

> 依据：摘要〔原文〕、第 3 节、第 4.6 节；未逐段精读，细节以原件为准。

## 关键实验

| 骨干 | 设置 | 数据集 | 结果 | 出处 |
| :-- | :-- | :-- | --: | :-- |
| ShuffleNetV2 + CSASFF + LEAM | 5-way 5/10/20-shot | PlantVillage（消融，Data-Split-1） | 基线 82.57% / 86.15% / 88.20% → 完整模型 91.20% / 94.00% / 95.33% | 表 9 |
| LitePlantProto | 5-way 5/10/20-shot | PlantDoc（Split-1） | 63.20% / 74.79% / 76.79%；5-shot、10-shot 比 TC-Loss 高 5.84% / 4.02%，20-shot 低 0.54% | 第 4.3 节 / 表 6 |
| LitePlantProto（84×84 输入） | 模型复杂度 | — | 4,157,500 参数，267.90 M FLOPs（基线 3,342,052 / 172.96 M） | 表 12 |

## 局限性

> [!warning] 失效边界（〔原文〕= 作者自己承认；〔数据〕= 从表或图读出；〔推断〕= 据机制判断）
> **1. 样本数继续增加时优势收窄甚至反转〔数据〕**
> PlantDoc Split-1 下 20-shot 比 TC-Loss 低 0.54%，Split-2 下 20-shot 低 1.80%（第 4.3 节）；作者解释为任务复杂度随数据量上升。
>
> **2. 融合模块带来明显计算增量〔数据〕**
> CSASFF 使参数由 3,344,985 增至 4,157,500、FLOPs 由 173.05 M 增至 267.90 M（表 12），轻量化只体现在骨干选择上。
>
> **3. 只按 FLOPs 衡量效率，没有端侧实测〔推断〕**
> 论文以 FLOPs 作为效率指标，未报告 Jetson、手机等设备上的时延、内存与功耗；若部署到真实边缘硬件，实际吞吐可能与 FLOPs 排序不一致。

## 摘要（原文）

Production quality is directly related to the economic development of agriculture. However, the growth of crops is susceptible to pest and disease infestations, which can negatively affect agricultural yields. Therefore, adopting efficient pest and disease identification methods is of the utmost importance. This paper proposes a lightweight few-shot learning model for crop pest and disease identification. The model utilizes a lightweight backbone network and incorporates adaptive spatial feature fusion to aggregate multi-scale features, thus avoiding feature redundancy and interference between multi-scale features. Additionally, a lightweight and efficient attention module is introduced to further explore the salient information in images from both channel and spatial dimensions. Experimental results demonstrate that, compared to the state-of-the-art methods in the field, the model achieved an average recognition accuracy improvement of 0.41% under the 10-shot setting on the PlantVillage dataset and improvements of 4.03% and 2.47% under the 5-shot and 10-shot settings, respectively, on the PlantDoc dataset. Furthermore, the model achieved a 1.46% increase in overall average recognition accuracy on the IP102 dataset, while also showing strong generalization capabilities on locally collected datasets.

## 关键词（原文）

Few-shot learning · Disease identification · Feature fusion · Attention mechanisms

## 我的笔记

> 读完在这写：它固定了什么变量、换了什么变量；能不能借到我的课题里。

## 关联

- 技术路线：[[Metric-based 度量学习]]
- 同路线：[[086 Revisiting Prototypical Network for Cross]]、[[088 A Novel Lightweight Multi-Scale Branching]]、[[082 AgriFewNet—A Lightweight RGB Few-Shot]]
- 对比：[[073 Prototypical Networks for Few-shot Learn]]、[[084 Prune-FSL Pruning-Based Lightweight]]、[[085 Enhancing Few-Shot Learning in Lightweight]]
- 背景：[[031 基于深度元学习的小样本图像分类研究综述]]
- 导入批次：[[收件箱导入记录]]

## 溯源

- 原路径：`收件箱/03_Lightweight_FSL_Crop_Pest_Disease_AI_Review_2025.pdf`
- 归档：`_attachments/收件箱/03_Lightweight_FSL_Crop_Pest_Disease_AI_Review_2025.pdf`
- 全文抽取：[[081 Accepted 2 July 2025 Published online 31]]（68445 字）
- 本卡正文由 AI 通读全文镜像后填写，数字未逐表人工核对。