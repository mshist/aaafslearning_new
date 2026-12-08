---
type: paper
title: "Meta R-CNN : Towards General Solver for Instance-level Few-shot Learning"
short: "Meta R-CNN"
authors: []
year: 2019
venue: "ICCV 2019"
arxiv: "1909.13032"
doi: ""
status: published
method_family: "Optimization-based"
application: []
tags: [paper, import]
cssclasses: [paper-card]
key_finding: "把 Faster R-CNN 的类别分支改成元学习器，实现少样本目标检测"
source_file: "科研/第七周/Meta R-CNN - Towards General Solver for Instance-level Low-shot Learning.pdf"
import_batch: "小样本学习论文"
text_chars: 60482
created: 2026-11-29
read_status: "未读"
core_method: "把元学习器接到检测框架上，形成 Meta R-CNN，处理实例级少样本"
---
# Meta R-CNN : Towards General Solver for Instance-level Few-shot Learning

> [!abstract] 一句话结论
> 把 Faster R-CNN 的类别分支改成元学习器，实现少样本目标检测
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | — |
| 出处 | ICCV 2019 · arXiv:1909.13032 · 2019 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | — |
| 原件 | [[_attachments/小样本学习论文/科研/第七周/Meta R-CNN - Towards General Solver for Instance-level Low-shot Learning.pdf\|打开原件]] |
| 全文 | [[正文 · 070 Meta R-CNN Towards General Solver for In]] |
| 原始目录 | 科研/第七周 |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/第七周/Meta R-CNN - Towards General Solver for Instance-level Low-shot Learning.pdf#height=850]]

## 方法要点

- 把元学习器接到检测框架上，形成 Meta R-CNN，处理实例级少样本
- 用支持集预测类别注意向量，对 ROI 特征做重加权
- 定位为「通用求解器」，同一套机制可扩展到分割

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 3 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{v}_c=\frac1K\sum\mathbf{z}_i^c$ | 类注意向量 | [[ƒ04 原型与类表示#F-23 均值原型，以及它为什么能降噪\|F-23]] |
> | 2 | $\mathbf{z}_q^c=\mathbf{z}_q\odot\sigma(\mathbf{W}[\mathbf{z}_c;\mathbf{z}_q])$ | 通道级重加权 | [[ƒ01 距离与相似度#F-05 注意力加权的类表示\|F-05]] |
> | 3 | $p(y=c|\mathbf{z}_q)=\mathrm{softmax}(\mathbf{w}_c^\top\mathbf{z}_q^c)$ | 分类输出 | [[ƒ02 softmax 与概率化#F-13 度量式输出层：为什么统一写 exp(-d)/sum\|F-13]] |

### 1. 设定

实例级少样本检测：每类只有 $K$ 个带框实例。图像里多个目标 + 复杂背景，把整图当分类样本不行——必须以 **ROI** 为单位。

### 2. 类别注意向量

对类 $c$，支持集 ROI 特征为 $\{\mathbf{z}_i^c\}$，聚合为类表示：

$$
\mathbf{v}_c=\frac{1}{K}\sum_{i=1}^{K}\mathbf{z}_i^c
$$

### 3. 注意力重加权

查询 ROI 特征 $\mathbf{z}_q$ 与该类表示做注意力，重加权后再分类：

$$
\mathbf{z}_q^{c}=\mathbf{z}_q\odot\sigma\big(\mathbf{W}[\mathbf{z}_q;\mathbf{v}_c]\big)
$$

$$
p(y=c\mid\mathbf{z}_q)=\mathrm{softmax}_c\big(\mathbf{w}_c^\top\mathbf{z}_q^{c}\big)
$$

关键在于 $\mathbf{z}_q$ 被 $\mathbf{v}_c$ **逐类**调制：同一个 ROI 对不同类别会有不同的有效特征。

### 4. 训练

$$
\mathcal{L}=\mathcal{L}_{\text{cls}}+\lambda\mathcal{L}_{\text{reg}}
$$

episodic：每轮抽类、每类抽 $K$ 个实例构成支持集。检测头共享，只有 $\mathbf{W},\mathbf{w}_c$ 由支持集前向算出（不梯度更新）——这是"元学习器"的轻量实现。

### 5. 为什么能扩展到分割

$\mathbf{z}_q$ 换成像素/掩码特征即可，机制不变：**支持集 → 类表示 → 逐类注意力 → 判别**。这就是"通用求解器"的含义——不依赖具体任务的输出形式。

> [!warning] 推导的边界
> ① 类表示用均值，少样本时受异常 ROI 影响大；② 逐类注意力使推理复杂度随类别数线性增长；③ 上述式子为按"类别注意向量 + ROI 重加权"描述重建〔推断〕，具体门控形式与是否用 sigmoid 须回原件核对。
>
> 证据："用支持集预测类别注意向量、对 ROI 特征重加权、定位为通用求解器"取自摘要与要点〔原文〕。

## 摘要（原文）

Resembling the rapid learningcapability of human, few- shot learning empowers vision systems to understand new concepts by trainingwith few samples. Leading approaches derived from meta-learning on images with a single visual object. Obfuscated by a complex background and multiple objects in one image, they are hard to promote the research of few-shot object detection/segmentation. In this work, we present a ﬂexible and general methodology to achieve these tasks. Our work extends Faster /Mask R-CNN by propos- ing meta-learning over RoI (Region-of-Interest) features in- stead of a full image feature. This simple spirit disentan- gles multi-object information merged with the background, without bells and whistles, enabling Faster /Mask R-CNN turn into a meta-learner to achieve the tasks. Speciﬁcally, we introduce a Predictor-head Remodeling Network (PRN) that shares its main backbone with Faster /Mask R-CNN. PRN receives images containing few-shot objects with their bounding boxes or masks to infer their class attentive vec- tors. The vectors take channel-wise soft-attention on RoI features, remodeling those R-CNN predictor heads to detect or segment the objects that are consistent with the classes these vectors represent. In our experiments, Meta R-CNN yields the stateof theart infew-shot object detection and im- proves few-shot object segmentation by Mask R-CNN.Code: https://yanxp.github.io/metarcnn.html.

## 关键词（原文）

—

## 我的笔记

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 应用领域：—
- 同批次：[[导入总表 2026-11-29]]

## 溯源

- 原件路径：`D:\小样本学习论文` → 已归档至 `_attachments/小样本学习论文/科研/第七周/Meta R-CNN - Towards General Solver for Instance-level Low-shot Learning.pdf`
- 全文抽取：[[正文 · 070 Meta R-CNN Towards General Solver for In]]（60482 字）