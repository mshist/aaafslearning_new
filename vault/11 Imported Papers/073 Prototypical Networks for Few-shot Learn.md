---
type: paper
title: "Prototypical Networks for Few-shot Learning"
short: "Prototypical Networks fo"
authors: ["Jake Snell"]
year: 2017
venue: "NeurIPS 2017"
arxiv: "1703.05175"
doi: ""
status: published
method_family: "Metric-based"
application: []
tags: [paper, import]
cssclasses: [paper-card]
key_finding: "用类内支持样本均值作原型、按距离分类，是 1-shot 强基线"
source_file: "科研/第八周/1703.05175v2.pdf"
import_batch: "小样本学习论文"
text_chars: 41012
created: 2026-11-29
read_status: "未读"
core_method: "每类的原型 = 支持样本嵌入的均值"
---
# Prototypical Networks for Few-shot Learning

> [!abstract] 一句话结论
> 用类内支持样本均值作原型、按距离分类，是 1-shot 强基线
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Jake Snell |
| 出处 | NeurIPS 2017 · arXiv:1703.05175 · 2017 |
| 技术路线 | [[Metric-based 度量学习]] |
| 应用领域 | — |
| 原件 | [[_attachments/小样本学习论文/科研/第八周/1703.05175v2.pdf\|打开原件]] |
| 全文 | [[正文 · 073 Prototypical Networks for Few-shot Learn]] |
| 原始目录 | 科研/第八周 |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/第八周/1703.05175v2.pdf#height=850]]

## 方法要点

- 每类的原型 = 支持样本嵌入的均值
- 在嵌入空间按距离最近原型分类，不做任何微调
- 比 Matching Networks 更简单、方差更小，是度量式的事实标准基线

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 5 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{p}_c=\frac1K\sum\mathbf{z}_i$ | 原型（均值降噪） | [[ƒ04 原型与类表示#F-23 均值原型，以及它为什么能降噪\|F-23]] |
> | 2 | $d_c=\Vert\mathbf{z}-\mathbf{p}_c\Vert^2$ | 距离 | [[ƒ01 距离与相似度#F-01 欧氏距离平方\|F-01]] |
> | 3 | $p\propto\exp(-d_c)$ | 距离转概率 | [[ƒ02 softmax 与概率化#F-13 度量式输出层：为什么统一写 exp(-d)/sum\|F-13]] |
> | 4 | $\frac{\partial\mathcal{L}}{\partial d_c}=p_c-\mathbb{1}[c=y]$ | 梯度在拉谁推谁 | [[ƒ03 损失函数#F-14 交叉熵（分类的默认损失）\|F-14]] |
> | 5 | $\mathcal{T}=(\mathcal{S},\mathcal{Q})$ | episode 设定 | [[ƒ05 Episode 与元学习#F-29 Episode（任务）的形式化\|F-29]] |

> [!abstract] 这一节怎么读
> 每一步都先说「**这一步在干什么**」，再给式子，再给一个能手算的数字例子。
> 符号不认识先翻 [[📐 数学预备]]。全文只需要你会：取平均、算距离、softmax。

### 0. 先说清要解决什么

给你 5 个**从没见过的类**，每类只有 3 张图（这叫 5-way 3-shot）。现在来一张新图，判断它属于哪一类。

普通分类器没法用——它训练时学的是"这 1000 个类各自的打分"，而这些类它压根没见过。

原型网络换了个思路：

> **别学"每个类长什么样"，去学一个"坐标空间"。在这个空间里，同类挨得近、异类离得远。分类时，算新图到每个类中心点的距离，谁近算谁。**

于是"分类"变成了"比距离"。整篇推导就是把这句话写成公式。

### 1. 记号表

| 符号 | 读法 | 含义 | 具体例子 |
| :-- | :-- | :-- | :-- |
| $x$ | 艾克斯 | 一张输入图片 | $224\times224\times3$ |
| $f_\phi$ | f-phi | 编码器网络，$\phi$ 是它的全部可训练权重 | ResNet-12 |
| $\mathbf{z}=f_\phi(x)$ | z | 图片被编码成的向量，叫**嵌入** | $d$ 维，$d=1600$ |
| $N$ | N | 这一次任务有几个类（N-way） | 5 |
| $K$ | K | 每类给几个样本（K-shot） | 3 |
| $\mathcal{S}$ | S（花体） | **支持集**：带标签的那批样本，共 $NK$ 个 | 15 个 |
| $\mathcal{S}_c$ | S-c | 支持集里属于第 $c$ 类的那些样本 | 3 个 |
| $\mathbf{p}_c$ | p-c | 第 $c$ 类的**原型**（prototype），即该类的代表向量 | $d$ 维 |
| $d(\mathbf{a},\mathbf{b})$ | — | 两个向量的距离 | 一个数 |
| $\mathcal{Q}$ | Q | **查询集**：要分类的那批样本 | 每类 15 个 |

### 2. 第一步：把图片变成向量

$$
\mathbf{z}=f_\phi(x)\in\mathbb{R}^{d}
$$

**这一步在干什么**：把一张 $224\times224\times3$ 的图片（15 万个数字）压成一个 1600 维向量。

**为什么必须先做这一步**：直接在像素上算距离是没意义的。同一张猫的照片，右移 10 个像素，逐像素欧氏距离就会变得巨大——但它是同一只猫。所以需要一个网络把"语义"提出来，把"位置、光照、背景"这些无关变化丢掉。

$f_\phi$ 就是这个"翻译器"。它的参数 $\phi$ 是**唯一被训练的东西**——注意这句话，后面会反复用到。

### 3. 第二步：算出每个类的"代表"——为什么是取平均

$$
\mathbf{p}_c=\frac{1}{|\mathcal{S}_c|}\sum_{(x_i,y_i)\in\mathcal{S}_c} f_\phi(x_i)
=\frac{1}{K}\sum_{i=1}^{K}\mathbf{z}_i^{(c)}
$$

**这个式子在说什么**：把第 $c$ 类的 $K$ 个向量**逐位相加再除以 $K$**，就是普通意义上的平均。

**手算一遍**。设 $d=2$，第 A 类 3 个样本嵌入是 $(1,1)$、$(2,1)$、$(3,2)$：

$$
\mathbf{p}_A=\frac{1}{3}\big[(1,1)+(2,1)+(3,2)\big]=\frac{1}{3}(6,4)=(2,\ 1.33)
$$

所以 A 类的原型就是点 $(2,1.33)$。直观上它落在三个样本的"重心"。

#### 为什么平均是合理的，而不是随便取一个

回到 [[ƒ04 原型与类表示#F-23 均值原型，以及它为什么能降噪|取平均为什么能降噪]] 里的模型：假设每个样本 = 类的真实代表 + 随机噪声，

$$
\mathbf{z}_i=\boldsymbol{\mu}_c+\boldsymbol{\epsilon}_i,\qquad \mathbb{E}[\boldsymbol{\epsilon}_i]=0,\quad \text{Var}(\boldsymbol{\epsilon}_i)=\sigma^2
$$

那么平均之后：

$$
\bar{\mathbf{z}}=\boldsymbol{\mu}_c+\frac{1}{K}\sum_i\boldsymbol{\epsilon}_i
\quad\Longrightarrow\quad
\text{方差}=\frac{\sigma^2}{K}
$$

噪声被压小 $K$ 倍。**这就是"5-shot 一定比 1-shot 准"的数学解释**：$K$ 从 1 到 5，原型的不确定度降到原来的 $1/\sqrt5\approx45\%$。

#### 为什么不用更复杂的做法

Matching Networks 用了注意力机制（让每个支持样本有权重），参数更多、更灵活。但样本极少时，**多出来的参数学不准，反而增加方差**。原型网络直接砍掉这些参数，只留一个"平均"，方差最小。

> 原文的表述是：原型网络体现了"更简单的归纳偏置（inductive bias）"，在数据极少的条件下反而更有利。这不是"简单所以好"，而是**简单换来了更低的估计方差**〔原文〕。

### 4. 第三步：算新样本到各原型的距离

$$
d_c=\big\|\mathbf{z}-\mathbf{p}_c\big\|^2=\sum_{j=1}^{d}(z_j-p_{c,j})^2
$$

**这一步在干什么**：查询样本 $\mathbf{z}$ 到第 $c$ 类原型 $\mathbf{p}_c$ 的**平方欧氏距离**，每类算一个，得到 $N$ 个数。

**手算**（接上例）：查询 $\mathbf{z}=(2,2)$，A 类原型 $(2,1.33)$：

$$
d_A=(2-2)^2+(2-1.33)^2=0+0.444=0.444
$$

#### 为什么用平方，不用开根号

两个原因：

1. **排序不变**。$\sqrt{\cdot}$ 是单调递增的，$\|\mathbf{a}\|<\|\mathbf{b}\|\Leftrightarrow\|\mathbf{a}\|^2<\|\mathbf{b}\|^2$。既然只用它比大小，开根号纯属浪费。
2. **求导更简单**。$\|\mathbf{z}-\mathbf{p}\|^2$ 对 $\mathbf{z}$ 求导是 $2(\mathbf{z}-\mathbf{p})$，是个干净的线性式；带根号会得到分母含范数的分式，后面推到梯度时很麻烦。

> [!warning] 注意一个尺度陷阱
> "平方距离"和"距离"差一个平方，**不是同一个量**。这里用在 softmax 里当 logit，所以尺度会影响概率的"尖锐程度"。第 5 节会看到这一点。

### 5. 第四步：把距离变成概率——softmax 在这里干什么

距离越小越可能是这一类，但距离不是概率。做两步转换：

**① 取负号**，把"越小越好"翻成"越大越好"（因为 softmax 喜欢大的）：

$$
s_c=-d_c
$$

**② softmax 归一化**：

$$
p(y=c\mid \mathbf{z})=\frac{\exp(-d_c)}{\sum_{c'=1}^{N}\exp(-d_{c'})}
$$

**这个式子在说什么**：$e^{-d_c}$ 是"第 $c$ 类的证据强度"，除以所有类证据之和，就得到概率。距离 0（完全重合）时证据为 $e^0=1$，距离越大证据越小。

**手算一遍**。3 个类，距离分别是 $d=[0.2,\ 1.0,\ 2.5]$：

| 类 | 距离 $d_c$ | $s_c=-d_c$ | $e^{s_c}$ | 概率 |
| :-- | :-- | :-- | :-- | :-- |
| A | 0.2 | $-0.2$ | 0.8187 | **0.645** |
| B | 1.0 | $-1.0$ | 0.3679 | 0.290 |
| C | 2.5 | $-2.5$ | 0.0821 | 0.065 |
| 合计 | — | — | 1.2687 | 1.000 ✓ |

A 类距离只有 B 类的 1/5，概率却是 2.2 倍——**softmax 在放大差距**。

#### 它其实就是一个"温度固定为 1"的分类器

把 $-d_c$ 看成 logit，上式就是标准 softmax，温度 $T=1$。有些后续工作把 $T$ 变成可学习的，或者改成 $-\gamma d_c$，本质都是在调"判决有多果断"。**看到 $\gamma$、$\tau$、$\alpha$ 乘在距离上，含义就是这个。**

### 6. 第五步：训练目标——损失从哪来

$$
\mathcal{L}(\phi)=-\frac{1}{|\mathcal{Q}|}\sum_{(x,y)\in\mathcal{Q}}\log p_\phi(y\mid x)
$$

**这个式子在说什么**：对查询集里每个样本，取"模型给正确答案的概率"的对数，取负，再对所有样本平均。就是标准的交叉熵。

**手算**（接上例，假设正确答案是 A，模型给 A 的概率 0.645）：

$$
\mathcal{L}=-\log 0.645=0.438
$$

如果模型把 A 判成最后一名（概率 0.065），损失变成 $-\log 0.065=2.73$——**同一份数据，错得越狠罚得越重**。

#### 关键点：谁在被训练

$\mathbf{p}_c$ 是**前向算出来的**，不是参数。它没有自己的可学习变量，只是 $\phi$ 的函数。所以梯度只回传到 $f_\phi$：

$$
\frac{\partial\mathcal{L}}{\partial\phi}
=\sum_{c}\frac{\partial\mathcal{L}}{\partial d_c}\cdot\frac{\partial d_c}{\partial \mathbf{p}_c}\cdot\frac{\partial\mathbf{p}_c}{\partial\phi}
$$

中间这一串的含义是：**损失推动原型移动 → 原型移动要求支持样本的嵌入移动 → 嵌入移动只能靠改编码器 $\phi$**。所以训练编码器的真实目的是：**让它输出的嵌入空间里，"平均后能分开类"这件事成立**。

### 7. 梯度到底在拉谁、推谁（这段最值得看）

对 $d_c$ 求偏导，结果非常干净：

$$
\frac{\partial\mathcal{L}}{\partial d_c}=p_c-\mathbb{1}[c=y]
$$

其中 $\mathbb{1}[c=y]$ 在"$c$ 就是正确答案"时等于 1，否则等于 0。分两种情况看：

**情况一：$c$ 是正确答案**（$c=y$）

$$
\frac{\partial\mathcal{L}}{\partial d_y}=p_y-1<0
$$

导数为**负**。梯度下降要"减去梯度"，所以 $d_y$ 会**变小**——正确类的距离被拉近。

**情况二：$c$ 是错误类**

$$
\frac{\partial\mathcal{L}}{\partial d_c}=p_c>0
$$

导数为**正**，$d_c$ 会**变大**——错误类的距离被推远。

> [!tip] 这个式子的意义
> 所有"度量学习"论文的核心机制都能归结到这一行：**softmax + 交叉熵 = 自动产生"拉近正确类、推远错误类"的力**。
> 力的大小正好是 $p_c$——**越像的错类，被推得越狠**（因为 $p_c$ 大）。这就是为什么模型会去处理"难负样本"，而不是平均用力。

### 8. 一次完整 episode 手算（2-way 3-shot）

为了能手工算，设 $d=2$、$N=2$、$K=3$、每类 1 个查询。

**支持集**：

| 类 | 三个样本 | 原型 |
| :-- | :-- | :-- |
| A | $(0,0),\ (0,1),\ (1,0)$ | $\mathbf{p}_A=(0.333,\ 0.333)$ |
| B | $(3,3),\ (3,4),\ (4,3)$ | $\mathbf{p}_B=(3.333,\ 3.333)$ |

**查询**：$\mathbf{z}=(2,2)$，真实类别是 **B**。

**第 1 步 · 算距离**

$$
d_A=(2-0.333)^2+(2-0.333)^2=1.667^2\times2=5.556
$$

$$
d_B=(2-3.333)^2+(2-3.333)^2=1.333^2\times2=3.556
$$

**第 2 步 · 转概率**

$$
e^{-5.556}=0.00387,\qquad e^{-3.556}=0.02857
$$

$$
p_B=\frac{0.02857}{0.00387+0.02857}=\frac{0.02857}{0.03244}=0.881
$$

**第 3 步 · 损失**

$$
\mathcal{L}=-\log 0.881=0.127
$$

**读这个结果**：$p_B=0.881$ 说明"判对了，但不够自信"（理想情况接近 1）。损失 0.127 会推动 $\mathbf{z}$ 再往 B 的原型靠一点。注意此时 $p_A=0.119$，所以推 A 的力也有 0.119，但小得多——**符合"越像的错类推得越狠"**。

### 9. 落成代码（十行以内）

```python
# x_s: (N*K, C, H, W) 支持集图像   y_s: (N*K,) 标签 0..N-1
# x_q: (N*Q, C, H, W) 查询集图像   y_q: (N*Q,)
z_s = encoder(x_s)                          # (N*K, d)
z_q = encoder(x_q)                          # (N*Q, d)

protos = z_s.view(N, K, d).mean(dim=1)      # (N, d)  ← 第 3 节的均值
dists  = torch.cdist(z_q, protos).pow(2)    # (N*Q, N) ← 第 4 节的平方距离
logits = -dists                             # ← 第 5 节的取负
loss   = F.cross_entropy(logits, y_q)       # ← 第 6 节
```

对照着看：**四行代码，对应四个式子**。原型网络之所以是"事实标准基线"，部分原因就是它短到可以背下来。

### 10. 为什么"取均值"在理论上站得住

上面只是给了直觉（降噪）。原文还给了更强的结论〔原文〕：

若把距离换成任意 **Bregman 散度** $d_\varphi$，且假设类条件分布属于**指数族**，那么"到原型的最近距离分类"等价于**该指数族下的最优（最大似然）分类器**。

用大白话说：**只要你的特征分布是"钟形的一族"（高斯、泊松等都算），"取均值 + 比距离"就不是一个凑合的启发式，而是那族分布下的正确答案。**

这也解释了它的局限——**前提是"一族一峰"**，见下。

> [!warning] 推导的边界：什么时候这套会失效
> **① 一类多个峰。** 均值假设每类只有一个中心。细粒度任务里"同一类"常有多个子类（比如"狗"包含各种姿态和品种），均值会落在两峰之间的空地上，**不代表任何一个真实样本**。这是原型网络在 CUB、meta-iNat 上明显掉点的根本原因。
>
> **② $K=1$ 时原型 = 单个样本**，方差 $\sigma^2$ 没有被压低，判决极不稳定。这是所有"1-shot 增强"工作（语义原型、数据增强、测试时增强）的出发点。
>
> **③ 距离固定为欧氏**，等于假设各维等权、互不相关。如果某几维是噪声、或者维度间强相关，欧氏距离会系统性偏差——这是马氏距离、可学习度量（如关系网络）要解决的问题。
>
> **④ 训练与测试的 episode 分布要一致。** 训练时用 5-way 5-shot，测试用 20-way 5-shot，性能会掉。这不是公式错了，是假设被破坏了。

### 证据

- 记号、式 (原型)、式 (softmax 分类)、式 (交叉熵)：原文第 2.1–2.3 节的标准形式〔原文〕
- "取均值的降噪解释"：由 $\text{Var}(\bar z)=\sigma^2/K$ 直接推出〔通用形式〕
- 梯度 $\partial\mathcal{L}/\partial d_c=p_c-\mathbb{1}[c=y]$：对交叉熵 + softmax 求导的标准结果〔通用形式〕，可自行验证
- Bregman 散度 / 指数族结论：原文第 3 节〔原文〕
- 2-way 3-shot 手算例子：本文按公式构造，数字可复算〔推断，用于教学〕

## 摘要（原文）

We propose prototypical networks for the problem of few-shot classiﬁcation, where a classiﬁer must generalize to new classes not seen in the training set, given only a small number of examples of each new class. Prototypical networks learn a metric space in which classiﬁcation can be performed by computing distances to prototype representations of each class. Compared to recent approaches for few-shot learning, they reﬂect a simpler inductive bias that is beneﬁcial in this limited-data regime, and achieve excellent results. We provide an analysis showing that some simple design decisions can yield substantial improvements over recent approaches involving complicated architectural choices and meta-learning. We further extend prototypical networks to zero-shot learning and achieve state-of-the- art results on the CU-Birds dataset.

## 关键词（原文）

—

## 我的笔记

## 关联

- 技术路线：[[Metric-based 度量学习]]
- 应用领域：—
- 同批次：[[导入总表 2026-11-29]]

## 溯源

- 原件路径：`D:\小样本学习论文` → 已归档至 `_attachments/小样本学习论文/科研/第八周/1703.05175v2.pdf`
- 全文抽取：[[正文 · 073 Prototypical Networks for Few-shot Learn]]（41012 字）