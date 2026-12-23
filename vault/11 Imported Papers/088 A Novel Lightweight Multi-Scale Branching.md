---
type: paper
title: "A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification"
short: "Sum12"
authors: ["Oriod Malo", "Alexandre Xavier Falcão", "Laurent Najman"]
year: 2026
venue: "IEEE Access 2026"
arxiv: "2611.00099"
doi: "10.1109/ACCESS.2026.3745693"
status: published
method_family: "Metric-based"
application: []
tags: [paper, import, inbox, 少样本学习 Few-Shot Learning, 轻量化模型, 原型网络 Prototypical Network, 多尺度特征融合]
cssclasses: [paper-card]
key_finding: "用 7 条卷积核尺寸和为 12 的并行卷积分支替换 ProtoNet 编码器，miniImageNet 5-way 1-shot/5-shot 从 48.28%/66.12% 升到 52.81%/69.45%。"
core_method: "设计 Sum12 多尺度分支卷积编码器：七条并行卷积分支的核尺寸组合之和均为 12，分支输出中心裁剪后逐元素平均，再交原型网络分类。"
read_status: "未读"
source_file: "收件箱/2611.00099.pdf"
import_batch: "2026-12-17 13:21"
text_chars: 122807
created: 2026-12-17
---

# A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification

> [!abstract] 一句话结论
> 针对原型网络默认编码器感受野单一的问题，提出轻量多尺度分支编码器 Sum12（七条并行卷积分支，核尺寸之和均为 12，逐元素平均融合）；在 miniImageNet 上 5-way 1-shot/5-shot 比复现的 ProtoNet 高 4.53 / 3.33 个百分点（52.81% / 69.45%），参数量约 1.89 M、FLOPs 约 146.7 M，作者报告其仍低于 ResNet-12 ProtoNet 同类结果。

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Oriod Malo / Alexandre Xavier Falcão / Laurent Najman |
| 出处 | IEEE Access 2026 · arXiv:2611.00099 · 2026 |
| 技术路线 | [[Metric-based 度量学习]] |
| 应用领域 | — |
| 代码 | — |
| 原件 | [[_attachments/收件箱/2611.00099.pdf\|打开原件]] |
| 全文 | [[088 A Novel Lightweight Multi-Scale Branching]] |
| 来源 | 收件箱/2611.00099.pdf |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/收件箱/2611.00099.pdf#height=850]]

## 方法要点

- 问题：ProtoNet 的编码器结构过于简单，缺少多尺度感受野；Inception 式多分支参数重，如何在几乎不增加计算成本的前提下增强嵌入表示尚未解决。
- 做法：输入先经两层 3×3 卷积 + BN + ReLU 的基础块，再送入七条并行卷积分支，每条分支的卷积核来自 {3, 6, 9} 且有序组合之和固定为 12（一条 3+3+3+3、一条 6+6、两条 3+9 与 9+3、三条 3+3+6 的排列）。
- 关键设计：分支内不做池化，较大卷积核的输出经中心裁剪对齐到共同空间尺寸，七条分支输出逐元素算术平均得到多尺度嵌入 Fsum（不做通道拼接，不引入可学习融合权重），之后直接使用 ProtoNet 原型均值 + 欧氏距离分类。
- 变体与端侧：还测试了膨胀卷积版本（Sum12 Dilated，FLOPs/参数量约为标准的 38%），并探索 INT8 量化以装入 STM32 NUCLEO-H753ZI 内存。

> 依据：摘要〔原文〕、第 III–IV 节、表 6；未逐段精读，细节以原件为准。

## 关键实验

| 骨干 | 设置 | 数据集 | 结果 | 出处 |
| :-- | :-- | :-- | --: | :-- |
| Sum12 编码器 vs 复现 ProtoNet | 5-way 1-shot / 5-shot | miniImageNet | ProtoNet 48.28 ± 0.81% / 66.12 ± 0.64% → Sum12 52.81 ± 0.85% / 69.45 ± 0.68%（+4.53 / +3.33 个百分点） | 表 5 |
| Sum12（5-Way 训练协议） | 5-way 1-shot / 5-shot | CIFAR-FS | 62.82 ± 0.75% / 80.20%（转为 20-Way 训练后 5-way 1-shot 71.93 ± 0.77%） | 第 V 节 / 表 |
| Sum12 vs ResNet-12 ProtoNet（文献值） | 5-way 1-shot / 5-shot | miniImageNet | Sum12 52.81 / 69.45 比 ResNet-12 ProtoNet 的 59.25 / 75.60 低 6.44 / 6.15 个百分点 | 第 V 节 |
| Sum12 / Sum12 Dilated | 编码器资源 | CIFAR-FS 输入尺寸 | 标准版 146,726,272 FLOPs、1,885,824 参数；膨胀版 56,352,768 FLOPs、741,696 参数 | 表 6 |
| 端侧可行性 | INT8 量化，STM32 NUCLEO-H753ZI | — | 膨胀版可装入片上内存预算，但片上 C 实现的余弦相似度偏低、MAE 偏高，尚未完成端到端功能验证 | 第 VI 节 / 结论 |

## 局限性

> [!warning] 失效边界（〔原文〕= 作者自己承认；〔数据〕= 从表或图读出；〔推断〕= 据机制判断）
> **1. 与更深骨干仍有明显差距〔数据〕**
> miniImageNet 上 Sum12 为 52.81% / 69.45%，比文献中 ResNet-12 ProtoNet 的 59.25% / 75.60% 低 6.44 / 6.15 个百分点（第 V 节）；作者也承认落后于 ResNet-12、WRN-28-10 等更深网络。
>
> **2. 端侧部署尚未打通〔原文〕**
> 摘要与结论明确称目标嵌入式平台上的完整端到端验证（含解决已观察到的实现偏差）仍是 future work；INT8 膨胀版虽能装进 STM32 内存，但片上 C 代码余弦相似度低、MAE 高。
>
> **3. 缺少正式显著性检验〔原文〕**
> 结论承认未做统计显著性检验；且 MedMNIST 上 BreastMNIST 方差较大，部分结果需谨慎解读。
>
> **4. Sum12 是精度-开销折中而非最强配置〔数据〕**
> 表 22 消融显示 Sum15、Sum18 在多数设置下精度更高，作者选 Sum12 是依据边际精度增益 vs GFLOPs/序列化模型大小的性价比判断；若只看精度，更大核和配置更优。

## 摘要（原文）

Few-Shot Learning (FSL) addresses classification scenarios in which only a small number of labeled examples are available for each class. This paper presents the Sum12 Multi-Scale branching encoder, a lightweight convolutional architecture designed to improve the embedding stage of Prototypical Networks without substantially increasing computational cost. The encoder uses seven parallel convolutional branches whose kernel-size combinations sum to 12, allowing local and broader spatial structures to be represented within a unified Multi-Scale feature space. The proposed architecture was evaluated on Omniglot, CIFAR-FS, FC100, and miniImageNet under controlled few-shot learning protocols and compared with the original Prototypical Network encoder and Inception-inspired branch variants. Additional ablation studies have investigated fusion strategies, dilated convolutions, branch compositions, and receptive field budget. Beyond few-shot learning, the encoder was also tested on the MedMNIST 2D benchmark to assess its behavior in conventional supervised medical image classification. Across these experiments, Sum12 generally improved the low-shot classification performance with respect to the basic ProtoNet encoder while preserving a compact model size. These properties suggest that the proposed encoder may be suitable for low-data visual recognition and resource-constrained intelligent imaging applications. However, complete end-to-end validation on the target embedded platform, including resolution of the observed implementation discrepancies, remains future work.

## 关键词（原文）

Few-shot learning, Lightweight neural networks, Low-shot image classification, Multi-Scale convolutional encoder, Prototypical networks, Resource-constrained medical imaging

## 我的笔记

> 读完在这写：它固定了什么变量、换了什么变量；能不能借到我的课题里。

## 关联

- 技术路线：[[Metric-based 度量学习]]
- 同路线：[[073 Prototypical Networks for Few-shot Learn]]、[[086 Revisiting Prototypical Network for Cross]]、[[081 Accepted 2 July 2025 Published online 31]]
- 对比：[[084 Prune-FSL Pruning-Based Lightweight]]、[[085 Enhancing Few-Shot Learning in Lightweight]]、[[083 Lightweight CNN–Transformer Hybrid Network]]
- 背景：[[030 基于度量的小样本分类方法研究综述]]
- 导入批次：[[收件箱导入记录]]

## 溯源

- 原路径：`收件箱/2611.00099.pdf`
- 归档：`_attachments/收件箱/2611.00099.pdf`
- 全文抽取：[[088 A Novel Lightweight Multi-Scale Branching]]（122807 字）
- 本卡正文由 AI 通读全文镜像后填写，数字未逐表人工核对。