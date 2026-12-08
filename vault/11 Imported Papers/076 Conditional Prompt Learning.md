---
type: paper
title: "Conditional Prompt Learning for Vision-Language Models"
short: "Conditional Prompt Learn"
authors: ["Kaiyang Zhou", "Jingkang Yang", "Chen Change Loy", "Ziwei Liu"]
year: 2022
venue: "CVPR 2022"
arxiv: "2203.05557"
doi: ""
status: published
method_family: "Model-based"
application: []
tags: [paper, import, inbox]
cssclasses: [paper-card]
key_finding: "用可学习的上下文向量替代手工提示，把 CLIP 适配到下游数据集"
source_file: "收件箱/2203.05557v2.pdf"
import_batch: "2026-11-29 17:59"
text_chars: 61446
created: 2026-11-29
read_status: "在读"
core_method: "诊断 CoOp：学到的静态提示在未见类上不泛化（base→new 明显掉点）"
---
# Conditional Prompt Learning for Vision-Language Models

> [!abstract] 一句话结论
> 用可学习的上下文向量替代手工提示，把 CLIP 适配到下游数据集
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Kaiyang Zhou / Jingkang Yang / Chen Change Loy / Ziwei Liu |
| 出处 | CVPR 2022 · arXiv:2203.05557 · 2022 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | — |
| 原件 | [[_attachments/收件箱/2203.05557v2.pdf\|打开原件]] |
| 全文 | [[正文 · 076 Conditional Prompt Learning]] |
| 来源 | 收件箱/2203.05557v2.pdf |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/收件箱/2203.05557v2.pdf#height=850]]

## 方法要点

- 诊断 CoOp：学到的静态提示在未见类上不泛化（base→new 明显掉点）
- 解法：用轻量网络按「每张图」生成 instance-conditional 提示向量
- 代价是多一次前向；收益是跨数据集与域外泛化显著改善

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{P}(x)=\pi_\theta(f(x))=\mathbf{P}_0+\Delta\mathbf{P}$ | 实例条件提示 | [[ƒ09 适配与提示#F-54 实例条件提示（CoCoOp）\|F-54]] |
> | 2 | $p\propto\exp(\cos(\mathbf{v}(x),\mathbf{w}_c(x))/T)$ | 余弦 + 温度 | [[ƒ01 距离与相似度#F-02 L2 归一化 + 余弦相似度\|F-02]] |

### 1. 诊断 CoOp 的问题

CoOp 学一组静态上下文向量 $\mathbf{P}\in\mathbb{R}^{L\times d}$，对**所有输入**共用：

$$
\mathbf{w}_c=E_T\big([\mathbf{P};\ \text{cls}_c]\big)
$$

问题：$\mathbf{P}$ 在基类上过拟合，未见类上掉点。原因是 $\mathbf{P}$ 是常数，无法对输入做条件化。

### 2. 元网络生成实例条件提示

$$
\mathbf{P}(x)=\pi_\theta\big(f(x)\big)\in\mathbb{R}^{L\times d}
$$

$\pi_\theta$ 是轻量 MLP（两层），$f(x)$ 是图像特征。每个输入有自己的提示。

### 3. 分类

$$
p(y=c\mid x)=\frac{\exp\big(\cos(\mathbf{v}(x),\mathbf{w}_c(x))/T\big)}{\sum_{c'}\exp\big(\cos(\mathbf{v}(x),\mathbf{w}_{c'}(x))/T\big)}
$$

$\mathbf{v}(x)$ 为图像特征、$\mathbf{w}_c(x)=E_T([\mathbf{P}(x);\text{cls}_c])$ 为条件化文本分类器。

### 4. 为什么能泛化

$$
\mathbf{P}(x)=\pi_\theta(f(x))=\mathbf{P}_0+\Delta\mathbf{P}(f(x))
$$

提示被分解为"全局基 $\mathbf{P}_0$ + 输入相关残差"。基类上学到的是 $\mathbf{P}_0$ 与 $\pi_\theta$ 的映射关系，新类只需新的 $f(x)$ 就能生成合适提示——**没有新的可学习参数**，因此 base→new 不掉点。

### 5. 代价

每张图多一次 $\pi_\theta$ 前向（很小），以及每张图的文本分类器都不同（无法预先缓存 $\mathbf{w}_c$，推理时需逐样本算文本嵌入，这是主要开销）。

> [!warning] 推导的边界
> ① 残差形式假设"提示的输入依赖是低维的"，若域差是全局性的（整幅图风格变），$\pi_\theta$ 学不到；② 逐样本文本嵌入使 batch 推理显著变慢；③ 上述为 CoCoOp 的标准形式，温度 $T$ 与 $\pi_\theta$ 结构细节须回原件核对。
>
> 证据："诊断 CoOp 静态提示不泛化、用轻量网络生成 instance-conditional 提示"取自摘要与要点〔原文〕。

## 局限性

> [!warning] 失效边界（证据分级：〔原文〕= 论文第 5 节明确承认；〔数据〕= 从 Table / Figure 读出；〔推断〕= 据机制判断）
> **1. 训练慢、显存占用大〔原文〕**
> 实例条件设计要求每张图的专属提示单独过一次文本编码器，无法像 CoOp 那样整批共享一次前向。实际只能 batch size = 1、训练 10 个 epoch，训练时间与显存代价高。
>
> **2. 新类上仍未打赢零样本 CLIP〔原文〕**
> 11 个数据集中有 7 个，unseen 准确率仍落后零样本 CLIP；只是把差距从 63.22% 缩小到 71.69%，未彻底填平手工提示与学习型提示的鸿沟。
>
> **3. 基类准确率小幅下降〔数据〕**
> Figure 3(b)：为换泛化，base accuracy 多数情况掉点在 3% 以内，本质是 base / new 之间的再平衡，并非无代价。
>
> **4. 域泛化提升不稳定，部分设置反低于 CoOp〔数据〕**
> Table 6（DOSCO-2k）：多个骨干的 P-Air 上 CoCoOp 低于 CoOp，如 ViT-B/32 为 19.5 vs 24.0、ViT-B/16 为 30.4 vs 32.4，更宽的上下文域偏移下收益不稳。
>
> **5. 适用边界〔推断〕**
> Meta-Net 仍在基类上训练，基类与新类差异极大时其自身可能过拟合；骨干全程冻结，只能改提示、无法纠正骨干本身的表征缺陷。

## 摘要（原文）

With the rise of powerful pre-trained vision-language models like CLIP, it becomes essential to investigate ways to adapt these models to downstream datasets. A recently proposed method named Context Optimization (CoOp) in- troduces the concept of prompt learning—a recent trend in NLP—to the vision domain for adapting pre-trained vision- language models. Speciﬁcally, CoOp turns context words in a prompt into a set of learnable vectors and, with only a few labeled images for learning, can achieve huge improve- ments over intensively-tuned manual prompts. In our study we identify a critical problem of CoOp: the learned con- text is not generalizable to wider unseen classes within the same dataset, suggesting that CoOp overﬁts base classes observed during training. To address the problem, we pro- pose Conditional Context Optimization (CoCoOp), which extends CoOp by further learning a lightweight neural net- work to generate for each image an input-conditional token (vector). Compared to CoOp’s static prompts, our dynamic prompts adapt to each instance and are thus less sensitive to class shift. Extensive experiments show that CoCoOp generalizes much better than CoOp to unseen classes, even showing promising transferability beyond a single dataset; and yields stronger domain generalization performance as well. Code is available at https://github.com/ KaiyangZhou/CoOp.

## 关键词（原文）

—

## 我的笔记

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 应用领域：[[软件工程（领域）]]
- 导入批次：[[收件箱导入记录]]

## 溯源

- 原路径：`收件箱/2203.05557v2.pdf`
- 归档：`_attachments/收件箱/2203.05557v2.pdf`
- 全文抽取：[[正文 · 076 Conditional Prompt Learning]]（61446 字）