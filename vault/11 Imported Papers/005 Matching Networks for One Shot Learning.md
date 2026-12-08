---
type: paper
title: "Matching Networks for One Shot Learning"
short: "Matching Networks for On"
authors: ["Oriol Vinyals"]
year: 2016
venue: "NIPS 2016"
arxiv: "1606.04080"
doi: ""
status: published
method_family: "Model-based"
application: []
tags: [paper, import]
cssclasses: [paper-card]
key_finding: "用注意力在支持集上做端到端可微的最近邻匹配，1-shot 也能训练"
source_file: "科研/第一周/1606.04080v2.pdf"
import_batch: "小样本学习论文"
text_chars: 50762
created: 2026-11-29
read_status: "未读"
core_method: "预测方式：用 attention kernel 对支持集做加权求和，$\hat{y}=\sum_i a(x,x_i)y_i$，不做梯度更新"
---
# Matching Networks for One Shot Learning

> [!abstract] 一句话结论
> 用注意力在支持集上做端到端可微的最近邻匹配，1-shot 也能训练
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Oriol Vinyals |
| 出处 | NIPS 2016 · arXiv:1606.04080 · 2016 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | — |
| 原件 | [[_attachments/小样本学习论文/科研/第一周/1606.04080v2.pdf\|打开原件]] |
| 全文 | [[正文 · 005 Matching Networks for One Shot Learning]] |
| 原始目录 | 科研/第一周 |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/第一周/1606.04080v2.pdf#height=850]]

## 方法要点

- 预测方式：用 attention kernel 对支持集做加权求和，$\hat{y}=\sum_i a(x,x_i)y_i$，不做梯度更新
- 端到端学习嵌入函数 + 注意力，使「训练时的任务分布」直接决定度量本身
- 提出 full context embedding：把整个支持集（而非单个样本）作为查询的上下文

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 3 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $a(x,x_i)=\mathrm{softmax}(c(f(x),g(x_i)))$ | 注意力核 | [[ƒ09 适配与提示#F-59 注意力（缩放点积）\|F-59]] |
> | 2 | $\hat y=\sum a(x,x_i)y_i$ | 加权投票预测 | [[ƒ01 距离与相似度#F-05 注意力加权的类表示\|F-05]] |
> | 3 | $\mathcal{L}=-\mathbb{E}_{\mathcal{T}}\sum\log\hat y_{y_q}$ | episode 上的 CE | [[ƒ03 损失函数#F-14 交叉熵（分类的默认损失）\|F-14]] |

### 1. 设定

支持集 $\mathcal{S}=\{(x_i,y_i)\}_{i=1}^{k}$，查询 $x$。目标是不做梯度更新，直接由 $\mathcal{S}$ 输出 $\hat y$。

### 2. 注意力核

$$
a(x,x_i)=\frac{\exp\big(c\big(f(x),g(x_i)\big)\big)}{\sum_{j=1}^{k}\exp\big(c\big(f(x),g(x_j)\big)\big)}
$$

$f$ 为查询侧嵌入、$g$ 为支持侧嵌入（可共享），$c$ 为余弦相似度。归一化使 $\sum_i a=1$，构成一个合法的权重分布。

### 3. 预测

$$
\hat{y}=\sum_{i=1}^{k}a(x,x_i)\,y_i
$$

$y_i$ 取 one-hot 时，$\hat y$ 直接是类别概率向量。**没有分类器参数**——分类器就是支持集本身。

### 4. 全上下文嵌入（FCE）

$f$ 不只依赖 $x$，还依赖整个 $\mathcal{S}$：

$$
f(x,\mathcal{S})=g\big(x,\mathcal{S}\big)
$$

实现上用双向 LSTM 或 self-attention 让 $\mathcal{S}$ 内样本互相调制。取一阶近似，嵌入的增量可写成

$$
f(x,\mathcal{S})\approx f(x)+\sum_{i}\beta(x,x_i)\,g(x_i)
$$

即"查询表示被支持集加权平移"——这一步让 1-shot 与 5-shot 的嵌入处在同一坐标系。

### 5. 训练

$$
\mathcal{L}=-\mathbb{E}_{\mathcal{T}}\Big[\sum_{q\in\mathcal{Q}}\log \hat y_{y_q}(q)\Big]
$$

端到端学 $f,g$ 与核尺度。训练任务分布与测试任务分布一致时，度量本身被"任务化"了。

### 6. 与原型网络的差别

| | Matching | Prototypical |
| :-- | :-- | :-- |
| 类表示 | 每个样本一个 | 类均值一个 |
| 权重 | 随查询变化 | 类内共享 |
| 复杂度 | $O(k)$ 逐样本 | $O(N)$ 逐类 |

$K=1$ 时两者等价；$K>1$ 时 Matching 更灵活但方差更大。

> [!warning] 推导的边界
> ① 注意力对所有支持样本归一化，$K$ 大时单个样本权重被稀释，5-shot 以上增益饱和；② 余弦核忽略特征幅值，幅值本身携带信息时（如置信度）会丢；③ FCE 的计算随 $|\mathcal{S}|^2$ 增长。
>
> 证据：注意力预测式 $\hat y=\sum_i a(x,x_i)y_i$ 与全上下文嵌入取自卡片要点与原文框架〔原文〕；与原型网络的对比为归纳〔推断〕。

## 摘要（原文）

Learning from a few examples remains a key challenge in machine learning. Despite recent advances in important domains such as vision and language, the standard supervised deep learning paradigm does not offer a satisfactory solution for learning new concepts rapidly from little data. In this work, we employ ideas from metric learning based on deep neural features and from recent advances that augment neural networks with external memories. Our framework learns a network that maps a small labelled support set and an unlabelled example to its label, obviating the need for ﬁne-tuning to adapt to new class types. We then deﬁne one-shot learning problems on vision (using Omniglot, ImageNet) and language tasks. Our algorithm improves one-shot accuracy on ImageNet from 87.6% to 93.2% and from 88.0% to 93.8% on Omniglot compared to competing approaches. We also demonstrate the usefulness of the same model on language modeling by introducing a one-shot task on the Penn Treebank.

## 关键词（原文）

—

## 我的笔记

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 应用领域：[[音频语音]]
- 同批次：[[导入总表 2026-11-29]]

## 溯源

- 原件路径：`D:\小样本学习论文` → 已归档至 `_attachments/小样本学习论文/科研/第一周/1606.04080v2.pdf`
- 全文抽取：[[正文 · 005 Matching Networks for One Shot Learning]]（50762 字）