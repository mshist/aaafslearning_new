---
type: paper
title: "Lightweight CNN–Transformer Hybrid Network with Contrastive Learning for Few-Shot Noxious Weed Recognition"
short: ""
authors: ["Ruiheng Li", "Boda Yu", "Boming Zhang", "Hongtao Ma", "Yihan Qin", "Xinyang Lv", "Shuo Yan"]
year: 2025
venue: "Horticulturae 2025"
arxiv: ""
doi: "10.3390/horticulturae11101236"
status: published
method_family: "Model-based"
application: []
tags: [paper, import, inbox, 少样本学习 Few-Shot Learning, 轻量化模型, 对比学习 Contrastive Learning, 农业视觉]
cssclasses: [paper-card]
key_finding: "轻量 CNN–Transformer 混合网络加伪标签与对比边界增强，Jetson Nano 18.9 FPS，稀有杂草 5-shot 准确率 80.32%。"
core_method: "设计 Lite-Conv 与 Lite-ViT 交替的轻量混合骨干，结合伪标签引导与对比边界增强模块训练。"
read_status: "未读"
source_file: "收件箱/05_Lightweight_CNN_Transformer_Weed_Horticulturae_2025.pdf"
import_batch: "2026-12-17 13:21"
text_chars: 71952
created: 2026-12-17
---

# Lightweight CNN–Transformer Hybrid Network with Contrastive Learning for Few-Shot Noxious Weed Recognition

> [!abstract] 一句话结论
> 针对边缘设备上有毒杂草少样本识别，提出轻量 CNN–Transformer 混合骨干 + 伪标签引导 + 对比边界增强的多策略框架：Jetson Nano 上 18.6 MB、18.9 FPS、5.1 W，标准分类准确率 88.43%，稀有杂草少样本分类 80.32%，比去掉伪标签/对比模块或仅用 CNN 的消融变体高约 13 个百分点。

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Ruiheng Li / Boda Yu / Boming Zhang / Hongtao Ma / Yihan Qin / Xinyang Lv / Shuo Yan |
| 出处 | Horticulturae 2025, 11, 1236 · 2025 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | — |
| 代码 | — |
| 原件 | [[_attachments/收件箱/05_Lightweight_CNN_Transformer_Weed_Horticulturae_2025.pdf\|打开原件]] |
| 全文 | [[083 Lightweight CNN–Transformer Hybrid Network]] |
| 来源 | 收件箱/05_Lightweight_CNN_Transformer_Weed_Horticulturae_2025.pdf |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/收件箱/05_Lightweight_CNN_Transformer_Weed_Horticulturae_2025.pdf#height=850]]

## 方法要点

- 问题：有毒杂草（rare/toxic weeds）样本稀缺且类别不平衡，纯 CNN 易过拟合，纯 Transformer/MobileViT 在边缘设备上又偏重，现有方法难以同时兼顾轻量化与少样本泛化。
- 做法：构建轻量混合骨干，Lite-Conv 块（3×3 深度可分离卷积 + 两层 1×1 逐点卷积）与 Lite-ViT 块（窗口注意力，token 数上限 196，stage 深度 L=2/3/4）交替堆叠，在局部纹理与长程依赖之间折中。
- 关键设计一（伪标签引导）：对无标注/稀有类图像生成高置信伪标签，配合类别原型队列与动态阈值筛选，把未标注数据纳入训练。
- 关键设计二（对比边界增强，CL）：拉近同类特征、推远异类特征，并对靠近类别边界的样本额外加边界对齐损失（boundary alignment loss），提高边界判别敏感性。
- 代价：训练阶段需要维护原型队列、伪标签筛选与对比分支；推理时只留主干网络，表 3 给出端侧模型大小与功耗。

> 依据：摘要〔原文〕、第 2 节方法；未逐段精读，细节以原件为准。

## 关键实验

| 骨干 | 设置 | 数据集 | 结果 | 出处 |
| :-- | :-- | :-- | --: | :-- |
| 轻量 CNN–Transformer 混合网络 | Jetson Nano 部署 | 自建有毒杂草数据 | 18.6 MB、0.41 GFLOPs、18.9 FPS、时延 52.9 ms、功耗 5.1 W | 表 3 |
| 同上 | 标准分类 | 自建有毒杂草数据 | Precision 89.64%、Recall 87.91%、F1 88.76%、Acc 88.43% | 摘要 / 第 3 节 |
| 完整模型 | 稀有类少样本 | 自建有毒杂草数据 | Acc 80.32%、F1 80.41%；去掉伪标签/对比模块或仅 CNN 为 65.87% / 66.63% / 67.83% | 表 4 |

## 局限性

> [!warning] 失效边界（〔原文〕= 作者自己承认；〔数据〕= 从表或图读出；〔推断〕= 据机制判断）
> **1. 依赖静态清晰图像，动态场景未验证〔原文〕**
> 第 4.2 节承认方法基于预先采集的静态图像，对田间运动模糊、枝叶遮挡、大风摆动与复杂光照的鲁棒性未做验证。
>
> **2. 伪标签与对比增强对物种/数据分布敏感〔原文〕**
> 第 4.2 节指出伪标签置信度与增强一致性在不同物候、不同物种间波动，少数类较多时一致性不稳；跨区域、跨季节泛化未探索。
>
> **3. 缺少与主流少样本方法的横向对比〔数据〕**
> 少样本结果只在自身消融变体（去伪标签、去对比、CNN-only）之间比较（表 4），没有与 ProtoNet、MAML 等标准 FSL 基线对比。
>
> **4. 端侧优势主要集中在自家混合结构〔数据〕**
> 表 3 中 MobileNetV2 的 FLOPs（0.31 G）与模型体积（14.0 MB）低于本文（0.41 G、18.6 MB），但 FPS 为 14.9 低于本文 18.9；轻量化的「更快」依赖特定硬件与实现。

## 摘要（原文）

In resource-constrained edge agricultural environments, the accurate recognition of toxic weeds poses dual challenges related to model lightweight design and the few-shot generalization capability. To address these challenges, a multi-strategy recognition framework is proposed, which integrates a lightweight backbone network, a pseudo-labeling guidance mechanism, and a contrastive boundary enhancement module. This approach is designed to improve deployment efficiency on low-power devices while ensuring high accuracy in identifying rare toxic weed categories. The proposed model achieves a real-time inference speed of 18.9 FPS on the Jetson Nano platform, with a compact model size of 18.6 MB and power consumption maintained below 5.1 W, demonstrating its efficiency for edge deployment. In standard classification tasks, the model attains 89.64%, 87.91%, 88.76%, and 88.43% in terms of precision, recall, F1-score, and accuracy, respectively, outperforming existing mainstream lightweight models such as ResNet18, MobileNetV2, and MobileViT across all evaluation metrics. In few-shot classification tasks targeting rare toxic weed species, the complete model achieves an accuracy of 80.32%, marking an average improvement of over 13 percentage points compared to ablation variants that exclude pseudo-labeling and self-supervised modules or adopt a CNN-only architecture. The experimental results indicate that the proposed model not only delivers strong overall classification performance but also exhibits superior adaptability for deployment and robustness in low-data regimes, offering an effective solution for the precise identification and ecological control of toxic weeds within intelligent agricultural perception systems.

## 关键词（原文）

weed management; weed recognition; edge AI; real-time vision; precision horticulture

## 我的笔记

> 读完在这写：它固定了什么变量、换了什么变量；能不能借到我的课题里。

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 同路线：[[081 Accepted 2 July 2025 Published online 31]]、[[082 AgriFewNet—A Lightweight RGB Few-Shot]]
- 对比：[[084 Prune-FSL Pruning-Based Lightweight]]、[[085 Enhancing Few-Shot Learning in Lightweight]]、[[088 A Novel Lightweight Multi-Scale Branching]]
- 导入批次：[[收件箱导入记录]]

## 溯源

- 原路径：`收件箱/05_Lightweight_CNN_Transformer_Weed_Horticulturae_2025.pdf`
- 归档：`_attachments/收件箱/05_Lightweight_CNN_Transformer_Weed_Horticulturae_2025.pdf`
- 全文抽取：[[083 Lightweight CNN–Transformer Hybrid Network]]（71952 字）
- 本卡正文由 AI 通读全文镜像后填写，数字未逐表人工核对。