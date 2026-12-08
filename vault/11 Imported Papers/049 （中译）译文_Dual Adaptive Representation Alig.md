---
type: paper
title: "（中译）译文_Dual Adaptive Representation Alignment for Cross-Domain Few-Shot Learning"
short: "（中译）译文_Dual Adaptive Rep"
authors: []
year: 
venue: "arXiv 预印本（编号待核）"
arxiv: ""
doi: ""
status: unknown
method_family: "Metric-based"
application: []
tags: [paper, import]
cssclasses: [paper-card]
key_finding: "少样本学习旨在通过学习基础知识来识别支持样本有限的新查询。 近期在此背景下的研究进展假设基础知识和新查询样本分布在相同的领域，但这对于实际应用通常并不可行。"
source_file: "科研/第一周/译文_Dual Adaptive Representation Alignment for Cross-Domain Few-Shot Learning.pdf"
import_batch: "小样本学习论文"
text_chars: 29211
created: 2026-11-29
year_status: 待核
read_status: "未读"
core_method: "原型特征对齐：把支持实例重校准为原型，再用可微闭式解把原型重投影到查询空间"
---
# （中译）译文_Dual Adaptive Representation Alignment for Cross-Domain Few-Shot Learning

> [!abstract] 一句话结论
> 少样本学习旨在通过学习基础知识来识别支持样本有限的新查询。 近期在此背景下的研究进展假设基础知识和新查询样本分布在相同的领域，但这对于实际应用通常并不可行。
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | — |
| 出处 | arXiv 预印本（编号待核） |
| 技术路线 | [[Metric-based 度量学习]] |
| 应用领域 | — |
| 原件 | [[_attachments/小样本学习论文/科研/第一周/译文_Dual Adaptive Representation Alignment for Cross-Domain Few-Shot Learning.pdf\|打开原件]] |
| 全文 | [[正文 · 049 （中译）译文_Dual Adaptive Representation Alig]] |
| 原始目录 | 科研/第一周 |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/第一周/译文_Dual Adaptive Representation Alignment for Cross-Domain Few-Shot Learning.pdf#height=850]]

## 方法要点

- 原型特征对齐：把支持实例重校准为原型，再用可微闭式解把原型重投影到查询空间
- 归一化分布对齐：用查询样本的先验统计（均值/方差）修正支持与查询之间的协变量偏移
- 两者组成渐进式元学习框架，兼顾快速适应与泛化
- 在 4 个 CDFSL 基准 + 4 个细粒度跨域基准上验证

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{A}^\star=\mathbf{Z}_q\mathbf{Z}_s^\top(\mathbf{Z}_s\mathbf{Z}_s^\top)^{-1}$ | 原型重投影 | [[ƒ04 原型与类表示#F-26 原型重投影（用查询集把原型"搬过去"）\|F-26]] |
> | 2 | $\mathbf{z}'=\frac{\mathbf{z}-\mu_s}{\sigma_s}\sigma_q+\mu_q$ | 一阶+二阶矩对齐 | [[ƒ06 估计与统计#F-36 协方差矩阵、特征分解与白化\|F-36]] |

> [!info] 读不懂先看 [[📐 数学预备]]
> 那一页把 softmax、交叉熵、距离、梯度、episode 这些工具各配了一个手算例子；这一节的每一步也都配了能自己代数字验算的例子。

> [!info] 这篇的角色
> 这是 [[062 Dual Adaptive Representation Alignment f]] 的**中文译文**，同一篇论文。
> 按本库约定，译文卡**不重复推导**（避免同一个式子在两处写成不同样子），而是做两件更有用的事：
> **① 术语中英对照**，②**把原文那两步"看起来玄"的操作翻译成明确的数学**。
> 所有公式以 [[062 Dual Adaptive Representation Alignment f]] 为准。

### 1. 记号表

| 符号 | 读法 | 含义 |
| :-- | :-- | :-- |
| $\mathbf{p}_c$ | p-c | 由支持集算出的类原型 |
| $\mathbf{Z}_s,\ \mathbf{Z}_q$ | Z-s / Z-q | 支持集 / 查询集的特征矩阵（按列排） |
| $\mathbf{A}$ | A | 把原型"重投影"到查询空间的线性映射 |
| $\lambda$ | lambda | 岭正则系数（防止 $\mathbf{A}$ 爆掉） |
| $\boldsymbol{\mu}_s,\ \boldsymbol{\sigma}_s$ | — | 支持集特征的均值 / 标准差 |
| $\boldsymbol{\mu}_q,\ \boldsymbol{\sigma}_q$ | — | 查询集特征的均值 / 标准差 |
| $\tilde{\mathbf{p}}_c$ | p-tilde | 重投影之后的原型 |
| $\|\cdot\|_F$ | F 范数 | 矩阵所有元素平方和开根（Frobenius 范数） |

### 2. 一句话概括这篇解决什么

跨域小样本（CDFSL）：训练用自然图像，测试用**完全不同的域**（医学影像、卫星图、素描）。这时支持集和查询集**分布都不一样**，原型直接算出来是偏的。

论文说：要修两件事，而且**分两步先后修**（渐进式）：

1. **原型特征对齐**：让支持集算出的原型，真的落在查询空间的"正确位置"；
2. **归一化分布对齐**：把支持集和查询集之间的**整体统计差异**（均值/方差）抹平。

第 1 步治"位置错"，第 2 步治"尺度错"。

### 3. 术语中英对照（读译文时容易对不上）

| 原文术语 | 译文常见写法 | 数学上的实际含义 |
| :-- | :-- | :-- |
| prototype / class prototype | 原型 / 类原型 | $\mathbf{p}_c=\frac1K\sum\mathbf{z}_i$ |
| recalibration | 重校准 | 对支持样本做一次加权/变换，再聚合成原型 |
| differentiable closed-form solution | 可微闭式解 | 岭回归的解析解，能反传梯度 |
| reprojection | 重投影 | 用一个线性映射把原型搬到查询空间 |
| covariate shift | 协变量偏移 | 输入分布变了，$p(x)$ 变但 $p(y\mid x)$ 不变 |
| normalization-based distribution alignment | 归一化分布对齐 | 用查询集统计量做标准化（AdaBN 式） |
| progressive meta-learning | 渐进式元学习 | 两个阶段串行，不是同时优化 |
| CDFSL | 跨域小样本 | Cross-Domain Few-Shot Learning |

**"可微闭式解"这个说法最容易误解**：它不是说"闭式解可以求导"，而是"**我们把闭式解直接写成一个前向运算，所以梯度能穿过它反传回去**"。下面第 4 节会看到它长什么样。

### 4. 第一步的数学：什么叫"把原型重投影到查询空间"

**问题的几何图像**：支持集特征云和查询集特征云是两团位置不同的点。原型是从支持云里算的中心，但你要在查询云里做分类，**这个中心落在了两团之间，谁都不像**。

**做法**：学一个线性映射 $\mathbf{A}$，把支持侧的原型搬到查询侧：

$$
\tilde{\mathbf{p}}_c=\mathbf{A}\,\mathbf{p}_c
$$

$\mathbf{A}$ 怎么定？用"最小二乘对齐"——让搬过去的支持特征，尽量贴合查询特征的分布：

$$
\mathbf{A}^\star=\arg\min_{\mathbf{A}}\ \|\mathbf{A}\mathbf{Z}_s-\mathbf{Z}_q\|_F^2+\lambda\|\mathbf{A}\|_F^2
$$

- $\mathbf{Z}_s\in\mathbb{R}^{d\times n_s}$：支持特征（按列排）
- $\mathbf{Z}_q$：查询特征
- 第二项 $\lambda\|\mathbf{A}\|^2$ 是**岭正则**，防止 $\mathbf{A}$ 爆掉（小样本下 $n_s$ 很小，不加正则必然过拟合）

**这个优化有解析解**（对 $\mathbf{A}$ 求导令 0）：

$$
\mathbf{A}^\star=\mathbf{Z}_q\mathbf{Z}_s^\top\big(\mathbf{Z}_s\mathbf{Z}_s^\top+\lambda\mathbf{I}\big)^{-1}
$$

**这就是"闭式解"**：不用迭代、不用梯度，一步算出来。

**为什么强调"可微"**：因为 $\mathbf{A}^\star$ 是 $\mathbf{Z}_s,\mathbf{Z}_q$ 的**显式函数**（只有矩阵乘法和求逆），而求逆是可微的。所以梯度可以从最终损失一路传回编码器：

$$
\frac{\partial\mathcal{L}}{\partial\phi}
=\frac{\partial\mathcal{L}}{\partial\mathbf{A}^\star}\cdot
\frac{\partial\mathbf{A}^\star}{\partial\mathbf{Z}_s}\cdot
\frac{\partial\mathbf{Z}_s}{\partial\phi}
$$

**这就把"一个解析解"变成了"网络里的一层"**。这是 2019 年后一批工作（如 TADAM、跨域对齐）共用的技巧。

**手算一个一维版本**（感受它在干什么）。设支持特征都在 $\{10,12\}$ 附近，查询特征在 $\{1,3\}$ 附近。不加映射，原型 $\approx11$，跟查询（$\approx2$）差得远。

拟合一个缩放 $a$：$\min_a \sum(a z_s-z_q)^2$，最优 $a=\frac{\sum z_sz_q}{\sum z_s^2}\approx\frac{11}{2}\cdot\frac{2}{11}\cdot\ldots$ 直观上 $a\approx 2/11\approx0.18$。

映射后原型 $0.18\times11\approx2$，**正好落到查询云中心**。

### 5. 第二步的数学：归一化分布对齐 = 用查询统计量做标准化

第一步修好了"中心位置"，但**尺度/形状**还不对：支持特征可能"摊得开"（方差大），查询特征"挤得紧"。

标准做法（和 BatchNorm / AdaBN 同源）：用**查询集的统计量**去标准化支持特征：

$$
\mathbf{z}'=\frac{\mathbf{z}-\boldsymbol{\mu}_s}{\boldsymbol{\sigma}_s}\odot\boldsymbol{\sigma}_q+\boldsymbol{\mu}_q
$$

**逐块读**：

1. $\frac{\mathbf{z}-\boldsymbol{\mu}_s}{\boldsymbol{\sigma}_s}$：先把支持特征**标准化**（减自己的均值、除自己的标准差）→ 变成零均值、单位方差。
2. $\times\boldsymbol{\sigma}_q+\boldsymbol{\mu}_q$：再用**查询集的**标准差和均值**反标准化** → 变成"查询集的尺度和位置"。

**这个式子在说什么**：把支持特征"翻译"成查询特征的方言——**去掉各自的统计指纹，只留形状**。

**手算**（一维）。支持特征均值 $\mu_s=11$、标准差 $\sigma_s=2$；查询均值 $\mu_q=2$、标准差 $\sigma_q=0.5$。

支持样本 $z=13$：

$$
z'=\frac{13-11}{2}\times0.5+2=1\times0.5+2=2.5
$$

原本 $13$ 在支持云里偏右一个标准差，映射后 $2.5$ 在查询云里也偏右一个标准差。**相对位置被保留，绝对尺度被对齐**。

#### 为什么这治的是"协变量偏移"

协变量偏移的假设是：$p(x)$ 变了，但 $p(y\mid x)$ **没变**。

标准化做的正是"把 $p(x)$ 的均值方差对齐"，而**不改变类别的相对结构**——所以它在理论上正好对应这个假设。**如果 $p(y\mid x)$ 也变了（概念偏移），这套就不管用了**，这是它的边界。

### 6. 两步为什么必须"先后"而不是"同时"

这是"渐进式"（progressive）的关键，值得想清楚：

- 若先做归一化对齐：支持特征被强行拉成"查询的统计量"，但它**位置本来就错**，拉过去后错得更隐蔽，第一步的重投影就失去了判断依据。
- 若只做重投影：位置对了，但尺度不匹配，距离计算仍然失真。

**顺序的作用是"先摆正位置，再统一尺度"**——几何上相当于先平移旋转、再缩放。反过来做，变换会互相干扰。

> [!note] 一个可以质疑的点
> 这个"必须先后"的论证是**几何直觉**，不是严格定理。理论上两步都是线性/仿射变换，**复合起来仍是仿射变换**，同时优化未必更差。
> 论文主张渐进更优，靠的是实验〔原文〕；机制解释属合理推测〔推断〕。读的时候要分清这两层。

> [!warning] 推导的边界
> **① 本节的公式是按方法描述重建的，不是译文原句的逐字对应。** 原译文的具体符号、是否有样本重校准（recalibration）这一中间步、$\lambda$ 的取法，请以 [[062 Dual Adaptive Representation Alignment f]] 和原件为准。
>
> **② 闭式解依赖"线性可对齐"假设。** 若两个域的关系是非线性的（如光学 → SAR），线性重投影只能对齐一阶矩，效果有限。
>
> **③ 用查询集统计量 = 转导式设定。** 需要一次拿到整批查询。单样本流式推理时，只能用运行均值近似，效果下降。
>
> **④ 求逆的数值风险。** $\mathbf{Z}_s\mathbf{Z}_s^\top+\lambda\mathbf{I}$ 在 $n_s$ 很小时条件数很差，$\lambda$ 太小会数值爆炸。
>
> **⑤ 跨域 + 小样本是双重困难。** 若域差异极大（医学影像 vs 自然图像），任何"对齐"都只能缓解，不能消除。

### 证据

- 两步框架（原型特征对齐 + 归一化分布对齐）、渐进式、四个 CDFSL 基准：卡片方法要点〔原文〕
- 岭回归闭式解 $\mathbf{A}^\star=\mathbf{Z}_q\mathbf{Z}_s^\top(\mathbf{Z}_s\mathbf{Z}_s^\top+\lambda\mathbf{I})^{-1}$：标准结果〔通用形式〕
- 标准化对齐式：AdaBN / 特征标准化标准形式〔通用形式〕
- 术语对照表：按译文用词与领域惯例整理〔推断〕
- 手算例（$z=13\to2.5$）：本文构造，可复算〔推断，用于教学〕
- **本卡不重复推导，主卡见 [[062 Dual Adaptive Representation Alignment f]]**

## 摘要（原文）

——少样本学习旨在通过学习基础知识来识别支持样本 有限的新查询。近期在此背景下的研究进展假设基础知识和新 查询样本分布在相同的领域，但这对于实际应用通常并不可行。 针对这一问题，我们提出解决目标领域中仅有极少样本的跨域 少样本学习问题。在此现实背景下，我们通过提出一种有效的 双自适应表示对齐方法，重点关注元学习器的快速适应能力。 在我们的方法中，首先提出了一种原型特征对齐，将支持实例 重新校准为原型，并使用可微闭式解对这些原型进行重新投影。 因此，通过跨实例和跨原型关系，可以将学习知识的特征空间 自适应地转换为查询空间。除了特征对齐外，我们还进一步提 出了一个归一化分布对齐模块，该模块利用查询样本的先验统 计信息来解决支持样本和查询样本之间的协变量偏移。通过这 两个模块，构建了一个渐进式元学习框架，以在极少样本的情 况下进行快速适应，同时保持其泛化能力。实验证据表明，我 们的方法在4个CDFSL基准测试和4个细粒度跨域基准测试上取 得了新的最优结果。 索引术语—自适应表示对齐、跨域、少样本学习。 一、

## 关键词（原文）

—

## 我的笔记

## 关联

- 技术路线：[[Metric-based 度量学习]]
- 应用领域：[[软件工程（领域）]]
- 同批次：[[导入总表 2026-11-29]]

## 溯源

- 原件路径：`D:\小样本学习论文` → 已归档至 `_attachments/小样本学习论文/科研/第一周/译文_Dual Adaptive Representation Alignment for Cross-Domain Few-Shot Learning.pdf`
- 全文抽取：[[正文 · 049 （中译）译文_Dual Adaptive Representation Alig]]（29211 字）