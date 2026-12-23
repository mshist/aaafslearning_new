---
type: paper
title: "Does Combining Parameter-efficient Modules Improve Few-shot Transfer Accuracy?"
short: ""
authors: ["Nader Asadi", "Mahdi Beitollahi", "Yasser Khalil", "Yinchuan Li", "Guojun Zhang", "Xi Chen"]
year: 2025
venue: "Artificial Intelligence for Engineering 2025"
arxiv: "2402.15414"
doi: "10.1049/aie2.12002"
status: published
method_family: "Optimization-based"
application: []
tags: [paper, import, inbox, 少样本学习 Few-Shot Learning, 参数高效微调 PEFT, LoRA, 模型组合]
cssclasses: [paper-card]
key_finding: "把多个上游任务的 LoRA 模块做均匀/可学习加权组合，少样本迁移精度超过全量微调与从零训 LoRA，最高领先 10.23%。"
core_method: "冻结基础模型，将多个预训练 LoRA 增量做等权平均或学习 softmax 加权平均后用于下游少样本适配。"
read_status: "未读"
source_file: "收件箱/2402.15414.pdf"
import_batch: "2026-12-17 13:21"
text_chars: 50393
created: 2026-12-17
---

# Does Combining Parameter-efficient Modules Improve Few-shot Transfer Accuracy?

> [!abstract] 一句话结论
> 检验「多个上游任务预训练的 LoRA 模块能否组合迁移」：均匀平均（Uniform）与学习加权（Learned）两种组合在少样本设定下均超过全量微调和从零训练 LoRA，论文称最高高出 10.23%；全量场景下 Learned 与常规 LoRA 精度相当且可训练参数少一个数量级。

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Nader Asadi / Mahdi Beitollahi / Yasser Khalil / Yinchuan Li / Guojun Zhang / Xi Chen |
| 出处 | Artificial Intelligence for Engineering 2025 · arXiv:2402.15414 · 2025 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | — |
| 代码 | — |
| 原件 | [[_attachments/收件箱/2402.15414.pdf\|打开原件]] |
| 全文 | [[087 Does Combining Parameter-efficient Modules]] |
| 来源 | 收件箱/2402.15414.pdf |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/收件箱/2402.15414.pdf#height=850]]

## 方法要点

- 问题：LoRA 模块已被各下游任务大量训练和共享，但组合这些已有模块能否提升对未见下游任务的少样本迁移，尚不清楚。
- 做法：冻结基础模型权重 $W_0$，加载 N 个上游任务训练好的 LoRA 增量 $\Delta W_n$，用组合后的权重 $W = W_0 +$ 组合增量 做下游适配。
- 关键设计一（Uniform Composition）：等权平均所有上游 LoRA 增量，$\hat{W} = W_0 + \frac{1}{N}\sum_n \Delta W_n$，不引入额外可训练参数（适合零/极少样本）。
- 关键设计二（Learned Composition）：为每个上游模块学一个 softmax 权重 $v_n$，做加权平均后再在下游少样本数据上适配。
- 实验场景：三类迁移——label shift（Split-CIFAR100 四个 25 类子集）、covariate shift（PACS 四个域）、task shift（视觉 ViT-base 六数据集、NLP Flan-T5-large 四数据集）；LoRA rank 16 作用于 q/k/v，视觉头 warmup 50 epoch。

> 依据：摘要〔原文〕、第 2–4 节；未逐段精读，细节以原件为准。

## 关键实验

| 骨干 | 设置 | 数据集 | 结果 | 出处 |
| :-- | :-- | :-- | --: | :-- |
| ViT-base（LoRA r=16） | PACS Art painting，1-shot | 视觉协变量偏移 | Classifier Tuning 46.37%、Full FT 50.28%、LoRA 44.66% → Uniform 56.88%、Learned 57.21% | 表 3 |
| ViT-base（LoRA r=16） | PACS Art painting，全量样本 | 视觉协变量偏移 | Learned 90.87%，Full FT 95.43%，LoRA 93.88% | 表 3 |
| Flan-T5-large | NLP 少样本任务（ARC） | 任务偏移 | Uniform 在 zero-shot 下提升 9.8%；Learned 在适应样本 <3 / <5 时分别优于 Full FT / LoRA | 表 2 |
| 两类骨干汇总 | 少样本迁移 | 视觉 + NLP | 两种组合在少样本下超过全量微调与从零训 LoRA，最高领先 10.23% | 结论 |

## 局限性

> [!warning] 失效边界（〔原文〕= 作者自己承认；〔数据〕= 从表或图读出；〔推断〕= 据机制判断）
> **1. 多样本/全量设置下不如常规微调〔数据〕**
> 表 3 中 PACS Art painting 全量样本时 Learned 为 90.87%，低于 LoRA 的 93.88% 与 Full FT 的 95.43%；优势集中在少样本区间。
>
> **2. 组合需要同时持有全部上游模块〔原文〕**
> 论文指出要组合 N 个上游 LoRA 模块需加载/保存它们；虽然 LoRA 单模块很小，但上游任务数量增大时显存/内存与存储线性增长，且 Learned 组合还增加少量可训练权重。
>
> **3. 只验证两种基础模型与少数基准〔原文〕**
> 视觉只用 ViT-base、NLP 只用 Flan-T5-large；未覆盖更大的 LLM/扩散模型或其它 PEFT 形式（如 Adapter、Prefix），泛化性待验证。
>
> **4. 1-shot 方差很大〔数据〕**
> 表 3 中 PACS Art painting 1-shot 的 Full FT 50.28±9.88、Uniform 56.88±11.02、Learned 57.21±11.56，标准差超过 9 个百分点；单次少样本结果波动大，需要多次采样才能稳定比较。

## 摘要（原文）

Parameter-efficient fine-tuning stands as the standard for efficiently fine-tuning large language and vision models on downstream tasks. Specifically, the efficiency of low-rank adaptation has facilitated the creation and sharing of hundreds of custom LoRA modules, each trained on distinct data from various downstream tasks. In this paper, we explore the composability of LoRA modules, examining if combining these pre-trained modules enhances generalization to unseen downstream tasks. Our investigation involves evaluating two approaches: (a) uniform composition, involving averaging upstream LoRA modules with equal weights, and (b) learned composition, where we learn the weights for each upstream module and perform weighted averaging. Our experimental results on both vision and language models reveal that in few-shot settings, where only a limited number of samples are available for the downstream task, both uniform and learned composition methods result in better transfer accuracy; outperforming full fine-tuning and training a LoRA from scratch. Moreover, in full-shot settings, learned composition performs comparably to regular LoRA training with significantly fewer number of trainable parameters. Our research unveils the potential of uniform composition for enhancing transferability in low-shot settings, without introducing additional learnable parameters.

## 关键词（原文）

—

## 我的笔记

> 读完在这写：它固定了什么变量、换了什么变量；能不能借到我的课题里。

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 同路线：[[085 Enhancing Few-Shot Learning in Lightweight]]、[[082 AgriFewNet—A Lightweight RGB Few-Shot]]
- 对比：[[077 Tip-Adapter Training-free Adaption of CLIP]]、[[079 Learning to Prompt for Vision-Language]]、[[080 ProKeR A Kernel Perspective on Few-Shot]]
- 背景：[[072 Model-Agnostic Meta-Learning for Fast Ad]]
- 导入批次：[[收件箱导入记录]]

## 溯源

- 原路径：`收件箱/2402.15414.pdf`
- 归档：`_attachments/收件箱/2402.15414.pdf`
- 全文抽取：[[087 Does Combining Parameter-efficient Modules]]（50393 字）
- 本卡正文由 AI 通读全文镜像后填写，数字未逐表人工核对。