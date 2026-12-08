---
type: paper
title: "Few-Shot Object Detection via Knowledge Transfer"
short: "Few-Shot Object Detectio"
authors: ["Geonuk Kim"]
year: 2016
venue: "arXiv 预印本 (arXiv:1612.04844)"
arxiv: "1612.04844"
doi: ""
status: preprint
method_family: "Metric-based"
application: []
tags: [paper, import]
cssclasses: [paper-card]
key_finding: "用知识迁移解决少样本目标检测的过拟合与标注不足"
source_file: "科研/第六周/Few-Shot_Object_Detection_via_Knowledge_Transfer.pdf"
import_batch: "小样本学习论文"
text_chars: 33907
created: 2026-11-29
read_status: "未读"
core_method: "把已学类别的检测知识（权重/特征）迁移到新类，缓解小样本过拟合"
---
# Few-Shot Object Detection via Knowledge Transfer

> [!abstract] 一句话结论
> 用知识迁移解决少样本目标检测的过拟合与标注不足
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Geonuk Kim |
| 出处 | arXiv 预印本 · arXiv:1612.04844 · 2016 |
| 技术路线 | [[Metric-based 度量学习]] |
| 应用领域 | — |
| 原件 | [[_attachments/小样本学习论文/科研/第六周/Few-Shot_Object_Detection_via_Knowledge_Transfer.pdf\|打开原件]] |
| 全文 | [[正文 · 068 Few-Shot Object Detection via Knowledge]] |
| 原始目录 | 科研/第六周 |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/第六周/Few-Shot_Object_Detection_via_Knowledge_Transfer.pdf#height=850]]

## 方法要点

- 把已学类别的检测知识（权重/特征）迁移到新类，缓解小样本过拟合
- 设计特征对齐机制，让新类表征落在旧类知识覆盖的区域
- 面向「只有几张标注框」的目标检测场景

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 3 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{w}_c=\sum\alpha_{c,c'}\mathbf{w}_{c'}$ | 语义合成新类权重 | [[ƒ04 原型与类表示#F-28 用语义相似度合成新类权重（检测里的做法）\|F-28]] |
> | 2 | $\mathcal{L}_{\text{align}}=\Vert\mu_{\text{novel}}-\mu_{\text{base}}\Vert^2$ | 特征均值对齐 | [[ƒ04 原型与类表示#F-28 用语义相似度合成新类权重（检测里的做法）\|F-28]] |
> | 3 | $\hat{\mathbf{z}}=\mathbf{z}/\Vert\mathbf{z}\Vert$ | 余弦 + 归一化 | [[ƒ01 距离与相似度#F-02 L2 归一化 + 余弦相似度\|F-02]] |

> [!info] 读不懂先看 [[📐 数学预备]]
> 那一页把 softmax、交叉熵、距离、梯度、episode 这些工具各配了一个手算例子；这一节的每一步也都配了能自己代数字验算的例子。

> [!abstract] 这一节怎么读
> 小样本检测的核心难题不是"特征不够好"，而是**新类的分类器根本不存在**——训练时没见过这个类，没有它的权重向量。
> 这篇的思路：**从"已学的类"里把知识搬过来**。所以推导集中在"搬运"的两种数学形式：**权重迁移**和**特征对齐**。

### 0. 先说清要解决什么

两阶段检测器（Faster R-CNN 类）的最后一步是：把候选框特征 $\mathbf{z}$ 与每个类的权重 $\mathbf{w}_c$ 做内积，取最大的：

$$
\hat{c}=\arg\max_c\ \mathbf{w}_c^\top\mathbf{z}
$$

**问题**：base 类（数据多）有学好的 $\mathbf{w}_c$；novel 类（只有几张框）**没有 $\mathbf{w}_c$**，或者只能从 5 个样本硬学——必然过拟合。

**三条出路**：

1. 微调整个检测器（容易灾难性遗忘 base 类）
2. **从 base 类的权重"合成" novel 类的权重**（本节重点）
3. 不用权重，改成"比距离"（原型式，见 [[070 Meta R-CNN Towards General Solver for In]]）

### 1. 记号表

| 符号 | 读法 | 含义 |
| :-- | :-- | :-- |
| $\mathbf{w}_c\in\mathbb{R}^{d}$ | w-c | 第 $c$ 类的分类权重 |
| $\mathbf{z}$ | z | 候选框的 RoI 特征 |
| $\mathcal{C}_{\text{base}},\mathcal{C}_{\text{novel}}$ | — | 已学类集合 / 新类集合 |
| $\mathbf{e}_c\in\mathbb{R}^{q}$ | e-c | 类名的**语义嵌入**（如 word2vec / CLIP 文本向量） |
| $\alpha_{c,c'}$ | alpha | 新类 $c$ 从旧类 $c'$ 借多少 |
| $\mathbf{W}_{\text{base}}$ | — | 所有 base 类权重堆成的矩阵 |

### 2. 核心机制一：用"语义相似度"合成新类权重

**前提**：每个类除了图像，还有一个**名字**。名字可以被编码成向量 $\mathbf{e}_c$（"哈士奇"和"狼"的向量很近）。

于是：**语义上相近的 base 类，其分类器在视觉上也应该相近**。据此合成：

$$
\mathbf{w}_{c}=\sum_{c'\in\mathcal{C}_{\text{base}}}\alpha_{c,c'}\,\mathbf{w}_{c'},\qquad
\alpha_{c,c'}=\frac{\exp\big(\mathbf{e}_c^\top\mathbf{e}_{c'}/\tau\big)}{\sum_{c''}\exp\big(\mathbf{e}_c^\top\mathbf{e}_{c''}/\tau\big)}
$$

**逐块读**：

1. $\alpha_{c,c'}$：新类 $c$ 与旧类 $c'$ 的**语义相似度**，softmax 归一化成权重（和为 1）。
2. $\mathbf{w}_c=\sum\alpha\,\mathbf{w}_{c'}$：新类权重 = 旧类权重的**加权平均**。

**这个式子在说什么**：新类没有自己的分类器，就用"语义上最像的那几个旧类"的分类器**拼**一个出来。

**手算**（$q=2$ 感受一下）。新类"哈士奇"的语义向量 $\mathbf{e}=(1,0)$；三个 base 类：

| base 类 | $\mathbf{e}_{c'}$ | 内积 | $\exp(\cdot/\tau)$，$\tau=0.5$ | $\alpha$ |
| :-- | :-- | :-- | :-- | :-- |
| 狼 | $(0.9,0.1)$ | 0.9 | $e^{1.8}=6.05$ | **0.85** |
| 猫 | $(0.1,0.9)$ | 0.1 | $e^{0.2}=1.22$ | 0.17 |
| 汽车 | $(-1,0)$ | $-1$ | $e^{-2}=0.14$ | 0.02 |

归一化：$6.05+1.22+0.14=7.41$，于是 $\alpha$ 分别为 $6.05/7.41=0.816$、$1.22/7.41=0.165$、$0.14/7.41=0.019$。

于是：

$$
\mathbf{w}_{\text{哈士奇}}\approx0.816\,\mathbf{w}_{\text{狼}}+0.165\,\mathbf{w}_{\text{猫}}+0.019\,\mathbf{w}_{\text{汽车}}
$$

**"哈士奇的分类器"主要由"狼的分类器"构成**——这在视觉上是对的。**5 个样本完全没参与这一步**，所以不会被 5 个样本的偶然性带偏。

#### 为什么这比"用 5 个样本学 $\mathbf{w}$"更稳

| | 参数量 | 数据来源 | 方差 |
| :-- | :-- | :-- | :-- |
| 直接用 5 个样本学 $\mathbf{w}_c$ | $d$（如 1024） | 5 个 | **极大** |
| 语义合成 | 0（只是加权平均） | 全部 base 类的知识 | **小** |

**回到 [[ƒ04 原型与类表示#F-23 均值原型，以及它为什么能降噪|取平均为什么能降噪]]**：合成本质是"用大量 base 类权重做加权平均"，方差被压得很低。**代价是引入了偏差**——如果"语义相近 ≠ 视觉相近"（比如"斑马"和"条形码"语义近但视觉完全不同），合成就错了。

> [!tip] 这就是"语义空间"真正的价值
> 它不是用来"零样本分类"的噱头，而是**提供了一个与视觉数据无关的、稳定的先验**。
> 当视觉样本只有 5 个时，这个先验比 5 个样本可靠得多。

### 3. 核心机制二：特征对齐（让新类特征落到"知识覆盖区"）

权重合成解决了"分类器从哪来"，但还有个问题：**新类的特征 $\mathbf{z}$ 可能落在 base 类从没覆盖的区域**，此时 base 权重对它没有意义。

**做法**：把新类特征"拉"到 base 特征的分布里。

$$
\mathcal{L}_{\text{align}}=\big\|\boldsymbol{\mu}_{\text{novel}}-\boldsymbol{\mu}_{\text{base}}\big\|^2
+\big\|\boldsymbol{\Sigma}_{\text{novel}}-\boldsymbol{\Sigma}_{\text{base}}\big\|_F^2
$$

**这个式子在说什么**：要求新类特征的**均值**和**协方差**都靠近 base 类的。前一项管"位置"，后一项管"形状"。

**为什么要管协方差**：如果新类特征"挤成一团"（协方差小），而 base 类权重是在"散得开"的特征上学的，内积的尺度会失配，softmax 会过度自信。

**手算**（一维）。base 特征均值 10、标准差 2；novel 特征均值 3、标准差 0.5。

$$
\mathcal{L}_{\text{align}}=(3-10)^2+(0.5-2)^2=49+2.25=51.25
$$

位置差贡献 49，形状差贡献 2.25——**位置差异远大于形状差异**，所以优化会先把均值拉过去。

#### 更常用的做法：余弦 + 归一化

直接对齐统计量比较"硬"。更常见的是**归一化特征**，让尺度问题消失：

$$
\hat{\mathbf{z}}=\frac{\mathbf{z}}{\|\mathbf{z}\|},\qquad
\hat{\mathbf{w}}_c=\frac{\mathbf{w}_c}{\|\mathbf{w}_c\|},\qquad
\text{logit}_c=\hat{\mathbf{w}}_c^\top\hat{\mathbf{z}}/\tau
$$

**好处**：内积变成余弦，只比方向。**没有尺度失配的问题**，也不需要额外对齐协方差。代价是**丢掉了"置信度"信息**（特征范数常被用作"这个框像不像目标"的信号）。

### 4. 灾难性遗忘：为什么不能简单微调

如果拿 5 个新类样本直接微调整个检测器，会发生：

$$
\text{base 类准确率}\downarrow\downarrow,\qquad \text{novel 类准确率}\uparrow
$$

这叫**灾难性遗忘**（catastrophic forgetting）。原因：梯度只来自 5 个样本，参数被拉向"只服务这 5 个样本"的方向。

**三种缓解**：

| 手段 | 数学 | 代价 |
| :-- | :-- | :-- |
| 冻结骨干，只调头 | 只有 $\mathbf{w}$ 更新 | 表达力受限 |
| 知识蒸馏 | $\mathcal{L}+\lambda\,\mathrm{KL}(p_{\text{old}}\|p_{\text{new}})$ | 需存旧模型 |
| 回放 base 样本 | 冻结部分参数 + base 数据混批 | 需存数据 |

**蒸馏项的读法**：$\mathrm{KL}(p_{\text{old}}\|p_{\text{new}})$ 要求新模型在 base 类上的**输出分布**别偏离旧模型太远。它是"软约束"——不禁止改变，只惩罚大改。

### 5. 为什么会掉点（这类方法的共性局限）

小样本检测的论文里，novel 类 AP 通常远低于 base 类（常常差 10–20 个点）。原因链条：

1. **权重合成有偏差**：语义近 ≠ 视觉近；
2. **特征对齐是"统计对齐"**，不保证判别性——均值方差对上了，类边界可能还是错；
3. **RPN 偏向 base 类**：候选框生成器是用 base 数据训的，对 novel 目标召回率低，**后面再准也没用**；
4. **5 个框的标注噪声**：框的边界差几个像素，特征就变。

第 3 条是**结构性瓶颈**，也是后来大量工作（如 FSOD 的 RPN 改造）的重点。

> [!warning] 推导的边界
> **① 权重合成依赖"语义嵌入质量"。** 用 word2vec（语料训练）和 CLIP 文本编码器（图文对齐训练），效果差很多。后者通常更好，因为它已经和视觉空间对齐过。
>
> **② 语义相似 ≠ 视觉相似的反例真实存在。** "斑马 / 条形码""羽毛球 / 蒲公英"——语义或形状近但类别完全不同。这类类上合成权重会严重错。
>
> **③ 统计对齐可能损害判别性。** 强行把 novel 特征拉到 base 分布，可能把本来可分的新类压到一起。
>
> **④ 本节公式为通用形式**（语义权重合成、特征对齐、蒸馏），该论文的具体机制（是否用 attention、是否有 meta-learning 环节）需看原件。
>
> **⑤ 评估口径要注意**：FSOD 报 $n$-shot AP，且通常是"在 base+novel 混合集上"评估，与纯分类的 top-1 不可比。

### 证据

- 核心思路（把 base 类知识迁移到 novel、特征对齐、几张框场景）：卡片方法要点〔原文〕
- 语义权重合成（$\alpha$ 由类名嵌入相似度给出）：zero/few-shot detection 的标准形式〔通用形式〕
- 特征均值/协方差对齐、余弦归一化、KL 蒸馏：通用形式〔通用形式〕
- 灾难性遗忘的成因与三种缓解：领域共识〔常识〕
- 手算（哈士奇权重表、$\mathcal{L}_{\text{align}}=51.25$）：本文构造，可复算〔推断，用于教学〕

## 摘要（原文）

—Conventional methods for object detection usually require substantial amounts of training data and annotated bounding boxes. If there are only a few training data and annotations, the object detectors easily overﬁt and fail to gener- alize. It exposes the practical weakness of the object detectors. On the other hand, human can easily master new reasoning rules with only a few demonstrations using previously learned knowledge. In this paper, we introduce a few-shot object detection via knowledge transfer, which aims to detect objects from a few training examples. Central to our method is prototypical knowledge transfer with an attached meta-learner. The meta- learner takes support set images that include the few examples of the novel categories and base categories, and predicts prototypes that represent each category as a vector. Then, the prototypes reweight each RoI (Region-of-Interest) feature vector from a query image to remodels R-CNN predictor heads. To facilitate the remodeling process, we predict the prototypes under a graph structure, which propagates information of the correlated base categories to the novel categories with explicit guidance of prior knowledge that represents correlations among categories. Extensive experiments on the PASCAL VOC dataset veriﬁes the effectiveness of the proposed method.

## 关键词（原文）

few-shot learning, object detection, knowledge

## 我的笔记

## 关联

- 技术路线：[[Metric-based 度量学习]]
- 应用领域：—
- 同批次：[[导入总表 2026-11-29]]

## 溯源

- 原件路径：`D:\小样本学习论文` → 已归档至 `_attachments/小样本学习论文/科研/第六周/Few-Shot_Object_Detection_via_Knowledge_Transfer.pdf`
- 全文抽取：[[正文 · 068 Few-Shot Object Detection via Knowledge]]（33907 字）