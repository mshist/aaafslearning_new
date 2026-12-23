---
type: paper
title: "Revisiting Prototypical Network for Cross Domain Few-Shot Learning"
short: "LDP-Net"
authors: ["Fei Zhou", "Peng Wang", "Lei Zhang", "Wei Wei", "Yanning Zhang"]
year: 2023
venue: "CVPR 2023"
arxiv: ""
doi: "10.1109/CVPR52729.2023.01921"
status: published
method_family: "Metric-based"
application: []
tags: [paper, import, inbox, 少样本学习 Few-Shot Learning, 跨域 Cross-Domain, 原型网络 Prototypical Network, 知识蒸馏 KD]
cssclasses: [paper-card]
key_finding: "把 ProtoNet 跨域退化归因于网络 simplicity bias，用全局-局部双分支蒸馏提出 LDP-Net，8 个跨域基准平均 1-shot 46.34%、5-shot 62.60%。"
core_method: "建立全局与局部裁剪双分支原型网络，用自图/跨图局部-全局知识蒸馏与局部分支 EMA 更新，促使模型学习跨域可迁移语义特征。"
read_status: "未读"
source_file: "收件箱/10_LDP-Net_Revisiting_Prototypical_Network_CVPR_2023.pdf"
import_batch: "2026-12-17 13:21"
text_chars: 46022
created: 2026-12-17
---

# Revisiting Prototypical Network for Cross Domain Few-Shot Learning

> [!abstract] 一句话结论
> 针对 ProtoNet 跨域少样本性能骤降的问题，论文将其归因于网络偏好颜色/形状等捷径特征的 simplicity bias，提出全局-局部双分支蒸馏原型网络 LDP-Net；在 8 个跨域基准上平均 1-shot 46.34%、5-shot 62.60%（不微调、不用目标域全数据），比当时次优方法高 1.49 / 1.02 个百分点。

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Fei Zhou / Peng Wang / Lei Zhang / Wei Wei / Yanning Zhang |
| 出处 | CVPR 2023 · 2023 |
| 技术路线 | [[Metric-based 度量学习]] |
| 应用领域 | — |
| 代码 | https://github.com/NWPUZhoufei/LDP-Net |
| 原件 | [[_attachments/收件箱/10_LDP-Net_Revisiting_Prototypical_Network_CVPR_2023.pdf\|打开原件]] |
| 全文 | [[086 Revisiting Prototypical Network for Cross]] |
| 来源 | 收件箱/10_LDP-Net_Revisiting_Prototypical_Network_CVPR_2023.pdf |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/收件箱/10_LDP-Net_Revisiting_Prototypical_Network_CVPR_2023.pdf#height=850]]

## 方法要点

- 问题：ProtoNet 在源域内很强，但换到新域少样本任务时性能骤降；作者归因于神经网络的 simplicity bias——模型抓住颜色、形状等只区分少数基类的捷径特征，而非可迁移语义特征。
- 做法：双分支原型网络——全局分支输入原图，局部分支输入查询图的 R=6 个随机局部裁剪（低分辨率局部块），两支共享同类原型构造方式做分类。
- 关键设计一（local-global 知识蒸馏）：自图蒸馏让全局预测与每个局部裁剪预测一致（$L_{self}$）；跨图蒸馏用同类另一张查询图的局部分支预测约束当前图全局预测（$L_{cross}$），防止局部分支坍塌。
- 关键设计二（cross-episode 蒸馏）：局部分支参数不直接梯度更新，而按全局分支参数的 EMA 更新（m=0.998），跨 episode 传递知识。
- 训练/测试：总损失 $L_{TS}=\sum L_{ce}+\lambda_1\sum L_{self}+\lambda_2\sum L_{cross}$（λ1=1.0、λ2=0.15）；ResNet-10 骨干先在源域 batch 预训练，再元训练 100 epoch（Adam，lr 0.001，5-way 5-shot 15 query）；测试只用全局分支 + 逻辑回归分类器，不在目标域微调。

> 依据：摘要〔原文〕、第 3–4 节；未逐段精读，细节以原件为准。

## 关键实验

| 骨干 | 设置 | 数据集 | 结果 | 出处 |
| :-- | :-- | :-- | --: | :-- |
| ResNet-10（LDP-Net） | 5-way 1-shot / 5-shot | CUB / Cars / EuroSAT / ISIC | CUB 47.70% / 68.94%；Cars 34.65% / 51.61%；EuroSAT 63.70% / 80.26%；ISIC 33.51% / 46.42% | 表 1 |
| LDP-Net（无微调、Case 1） | 8 个目标域平均 1-shot / 5-shot | CD-FSC 八域 | 46.34% / 62.60%，比次优方法高 1.49 / 1.02 个百分点 | 表 2 / 表 3 |
| LDP-net†（用目标域训练集全数据，Case 2） | 8 域平均 1-shot / 5-shot | CD-FSC 八域 | 50.85% / 64.10%，比 RDC† 高 2.02 / 4.27 个百分点 | 表 3 |
| 推理协议 | 不微调 | 八个目标域 | 测试时丢弃局部分支，用全局分支特征训练逻辑回归 | 第 3–4 节 |

## 局限性

> [!warning] 失效边界（〔原文〕= 作者自己承认；〔数据〕= 从表或图读出；〔推断〕= 据机制判断）
> **1. 大域偏移数据集上仍不理想〔原文〕**
> 结论承认在域偏移很大（domain shift 大）的数据集（如 ChestX、ISIC 皮肤镜图像）上 LDP-net 仍远不能令人满意，未来需增加训练数据多样性或更强模型适配。
>
> **2. EuroSAT 5-shot 并非全面占优〔数据〕**
> 表 1 中 EuroSAT 5-shot 为 80.26%，低于 ProtoNet++ 的 81.44%；论文的主要优势体现在 8 域平均值与其他基准上。
>
> **3. 目标域全数据可用时上限有限〔数据〕**
> 即使用上目标域全数据（Case 2），1-shot 也只有 50.85%、5-shot 64.10%（表 3），说明域偏移瓶颈未被根本消除。
>
> **4. 训练阶段开销较高〔推断〕**
> 元训练时每个查询图要额外构造 6 个局部裁剪并同时前向全局/局部分支；若算力受限，训练显存/时间成本会明显增加（推理阶段已丢弃局部分支）。

## 摘要（原文）

Prototypical Network is a popular few-shot solver that aims at establishing a feature metric generalizable to novel few-shot classification (FSC) tasks using deep neural networks. However, its performance drops dramatically when generalizing to the FSC tasks in new domains. In this study, we revisit this problem and argue that the devil lies in the simplicity bias pitfall in neural networks. In specific, the network tends to focus on some biased shortcut features (e.g., color, shape, etc.) that are exclusively sufficient to distinguish very few classes in the meta-training tasks within a pre-defined domain, but fail to generalize across domains as some desirable semantic features. To mitigate this problem, we propose a Local-global Distillation Prototypical Network (LDP-net). Different from the standard Prototypical Network, we establish a two-branch network to classify the query image and its random local crops, respectively. Then, knowledge distillation is conducted among these two branches to enforce their class affiliation consistency. The rationale behind is that since such global-local semantic relationship is expected to hold regardless of data domains, the local-global distillation is beneficial to exploit some cross-domain transferable semantic features for feature metric establishment. Moreover, such local-global semantic consistency is further enforced among different images of the same class to reduce the intra-class semantic variation of the resultant feature. In addition, we propose to update the local branch as Exponential Moving Average (EMA) over training episodes, which makes it possible to better distill cross-episode knowledge and further enhance the generalization performance. Experiments on eight cross-domain FSC benchmarks empirically clarify our argument and show the state-of-the-art results of LDP-net. Code is available in https://github.com/NWPUZhoufei/LDP-Net

## 关键词（原文）

—

## 我的笔记

> 读完在这写：它固定了什么变量、换了什么变量；能不能借到我的课题里。

## 关联

- 技术路线：[[Metric-based 度量学习]]
- 同路线：[[073 Prototypical Networks for Few-shot Learn]]、[[088 A Novel Lightweight Multi-Scale Branching]]、[[081 Accepted 2 July 2025 Published online 31]]
- 对比：[[085 Enhancing Few-Shot Learning in Lightweight]]、[[084 Prune-FSL Pruning-Based Lightweight]]
- 背景：[[066 Understanding Cross-Domain Few-Shot Lear]]、[[030 基于度量的小样本分类方法研究综述]]
- 导入批次：[[收件箱导入记录]]

## 溯源

- 原路径：`收件箱/10_LDP-Net_Revisiting_Prototypical_Network_CVPR_2023.pdf`
- 归档：`_attachments/收件箱/10_LDP-Net_Revisiting_Prototypical_Network_CVPR_2023.pdf`
- 全文抽取：[[086 Revisiting Prototypical Network for Cross]]（46022 字）
- 本卡正文由 AI 通读全文镜像后填写，数字未逐表人工核对。