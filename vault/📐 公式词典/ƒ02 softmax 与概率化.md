---
type: index
title: "ƒ02 softmax 与概率化"
tags: [formula-dict, probability]
cssclasses: [paper-card]
---

# ƒ02 softmax 与概率化

> [!abstract] 这一册收什么
> 一切"把分数变成概率"的公式。35 个公式块命中这里，是全库第二大的族。
> 原理在 [[04 信息论与 softmax#一、softmax：把分数变成概率]]，本册讲各论文的**变体与动机**。

---

### F-09 softmax 本体，以及它为什么可以"平移不变"

$$
p_c=\mathrm{softmax}(\mathbf{s})_c=\frac{e^{s_c}}{\sum_{k=1}^{C}e^{s_k}}
$$

**怎么推出来**

1. 想找一个函数，输入任意实数分数 $s_c\in\mathbb{R}$，输出满足：① 每个 $p_c>0$；② 和为 1；③ 分数高的概率大；④ 可导。
2. 先做①③：指数 $e^{s_c}>0$ 且单调递增。
3. 再做②：除以总和归一化。
4. 于是 $\displaystyle p_c=\frac{e^{s_c}}{\sum_k e^{s_k}}$。这是**唯一**同时满足"正、和为一、单调、可微"的最简形式。

**平移不变性**：把所有权重加同一个常数 $a$，

$$
\frac{e^{s_c+a}}{\sum_k e^{s_k+a}}=\frac{e^a e^{s_c}}{e^a\sum_k e^{s_k}}=\frac{e^{s_c}}{\sum_k e^{s_k}}
$$

分子分母的 $e^a$ 约掉了。**工程意义**：代码里要先减去 $\max_k s_k$ 再取指数，否则 $s$ 稍大就溢出成 `inf/nan`。这不是技巧，是公式本身允许的。

**有什么用**

把 logit 翻译成"各类的概率"，从而可以算交叉熵、可以做阈值拒识、可以做置信度排序。

**谁用、怎么改**

| 论文 | 具体形式 | 改了什么 | 为什么 |
| :-- | :-- | :-- | :-- |
| [[073 Prototypical Networks for Few-shot Learn]] | $\exp(-d_c)/\sum\exp(-d_{c'})$ | logit = 负距离 | 度量式方法的统一出口 |
| [[06 VISION]] | $\mathrm{softmax}(\mathbf{W}\mathbf{h}_q)_c$ | 线性头 | 有可学分类权重，不必用距离 |
| [[023 基于元学习的小样本漏洞检测模型]] | $\hat y=\mathrm{softmax}(\cdot)$ + CE | 标准 | 元学习内层也是分类问题 |
| [[064 Revisiting Logistic-softmax Likelihood i\|064 Revisiting Logistic-]] | 与 logistic-softmax 对比 | 换族 | 见 F-12 |

**什么时候坏**

- 类别数 $C$ 极大时（如开放词表），分母要对所有类求和，不可行 → 负采样、层次 softmax、或改成 sigmoid 多标签。
- 存在"都不像"的样本时 softmax 仍会强行给一个类高概率（因为和为 1）→ 必须配合**拒识阈值**（见 F-55 的拒识写法）。

---

### F-10 温度参数 T

$$
p_c=\frac{e^{s_c/T}}{\sum_k e^{s_k/T}},\qquad T>0
$$

**怎么推出来**

1. F-09 里的 $s_c$ 是"原始分数"。如果分数差距只有 0.1，softmax 后几乎是均匀分布，信息被抹平。
2. 那就把分数**整体放大**再进 softmax：$s_c\to s_c/T$。
3. 令 $T<1$：分数差被放大 $1/T$ 倍 → 分布更尖（锐化）。令 $T>1$：分数差被压缩 → 分布更平（软化）。
4. 极限：$T\to0$ 时变成 one-hot（argmax）；$T\to\infty$ 时变成均匀分布。

**手算**

分数 $(2,1,0)$：

| $T$ | $\exp(s/T)$ | softmax |
| :-- | :-- | :-- |
| 1 | $7.39,\ 2.72,\ 1$ | $(0.665,\ 0.245,\ 0.090)$ |
| 0.5 | $54.6,\ 7.39,\ 1$ | $(0.867,\ 0.117,\ 0.016)$ |
| 2 | $2.72,\ 1.65,\ 1$ | $(0.506,\ 0.307,\ 0.187)$ |

**有什么用**

三种用法，动机完全不同：

| 用法 | 谁 | 为什么 |
| :-- | :-- | :-- |
| **锐化**（$T<1$）提高伪标签置信度 | [[14 SWIFT]] | 半监督里要让高置信样本"更确定"，才能过阈值筛出干净伪标签 |
| **软化**（$T>1$）做知识蒸馏 / 校准 | [[067 Angular Isotonic Loss Guided Multi-Layer\|067 Angular Isotonic Los]] | 教师模型的软标签携带类间相似度信息，$T$ 越大信息越多 |
| **统一量纲** | [[076 Conditional Prompt Learning\|076 Conditional Prompt L]] | 余弦相似度只在 $[-1,1]$，不除温度 softmax 太钝 |
| **控制"软"的程度** | [[064 Revisiting Logistic-softmax Likelihood i\|064 Revisiting Logistic-]] | 讨论 logistic-softmax 时 $T$ 是独立旋钮，与 softmax 的 $T$ 语义不同 |

**什么时候坏**

- $T$ 太小 → 梯度消失（除正确类外概率全是 0，梯度趋 0）。
- $T$ 是**推理期**参数，训练时 $T=1$ 而推理时 $T\ne1$，会导致校准漂移（分数不再等于置信度）。

---

### F-11 sigmoid（二分类 / 多标签）

$$
\sigma(u)=\frac{1}{1+e^{-u}},\qquad \hat p=\sigma(\mathbf{w}^\top\mathbf{h}+b)
$$

**怎么推出来**

1. 二分类只需要"一个数表示属于正类的概率"，不需要 $C$ 个分数归一化。
2. 取 $\sigma(u)=1/(1+e^{-u})$：$u\to+\infty$ 时 →1，$u\to-\infty$ 时 →0，$u=0$ 时 =0.5，且处处可导。
3. 它和 softmax 的关系：二类 softmax 若令 $s_1=u,\ s_2=0$，则 $p_1=e^u/(e^u+1)=\sigma(u)$。**sigmoid 是 softmax 在 $C=2$ 的特例**。
4. 导数极简洁：$\sigma'(u)=\sigma(u)(1-\sigma(u))$，这让梯度计算几乎免费。

**有什么用**

① 二分类头（小样本里"是/不是该类"的判别）；② 多标签（每类独立判定，不需要互斥）；③ 门控（$0\sim1$ 的软开关）。

**谁用、怎么改**

| 论文 | 形式 | 用途 |
| :-- | :-- | :-- |
| [[17 SetFit Bug Report]] | $\hat p=\sigma(\mathbf{w}^\top\mathbf{h}+b)$ | 对比学习之后的极简线性头，证明"头不重要，嵌入才重要" |
| [[029 基于度量学习的小样本零器件表面缺陷检测]] | $s_k=\sigma(\mathbf{w}_{\text{obj}}^\top\mathbf{z})$ | RPN 的 objectness 打分 |
| [[070 Meta R-CNN Towards General Solver for In\|070 Meta R-CNN Towards G]] | $\sigma(\mathbf{W}[\mathbf{z}_c;\mathbf{z}_q])$ | 通道注意力门控 |
| [[22 Accident Anticipation]] | $\hat y_t=\sigma(\mathbf{w}^\top\mathbf{h}^{(L)})$ | 逐时刻事故概率 |

**什么时候坏**

- 多标签场景误用 softmax → 类别互相抢概率，正确类被压制。
- 单标签场景误用 sigmoid → 各类概率之和不为 1，无法直接当分布用。

---

### F-12 logistic-softmax（有序/独立伯努利拼出来的分布）

$$
p(y=c\mid\mathbf{f})=\sigma(f_c)\prod_{k=1}^{c-1}\big(1-\sigma(f_k)\big)
$$

**怎么推出来**

1. 设想把类别排成一列，样本"停在"第 $c$ 类，需要：前 $c-1$ 类都"没停"（各以 $1-\sigma(f_k)$ 的概率跳过），第 $c$ 类"停"（概率 $\sigma(f_c)$）。
2. 各步独立，所以概率相乘 → 上式。
3. 它天然满足 $\sum_c p(y=c)=1$（因为"最终一定停在某一类"，这是几何分布的归一性）。
4. **和 softmax 的差别**：softmax 让所有类**互相竞争**（分母耦合）；logistic-softmax 让各类**独立判定**再串起来（无分母）。

**有什么用**

当类别有**顺序**（轻/中/重），或需要"各类独立证据可加"时更有优势；计算上只需 $C$ 个 sigmoid 而非一个 $C$ 项和，便于并行/分布式。

**谁用、怎么改**

| 论文 | 立场 | 理由 |
| :-- | :-- | :-- |
| [[064 Revisiting Logistic-softmax Likelihood i\|064 Revisiting Logistic-]] | 主张 logistic-softmax | 小样本下 softmax 的"竞争归一"会把支持集里没出现的类也压低，导致过度自信；logistic 版更平、校准更好 |
| [[073 Prototypical Networks for Few-shot Learn]] | 用 softmax | 类别互斥且封闭，竞争归一正是想要的 |

**什么时候坏**

- 类别**无序且互斥**时，logistic-softmax 反而给了不该有的"顺序结构"，性能通常不如 softmax。
- $C$ 很大时乘积项增多，长尾处下溢（需 log 域计算）。

---

### F-13 度量式输出层：为什么统一写 exp(-d)/sum

$$
p(y=c\mid\mathbf{z})=\frac{\exp\big(-d(\mathbf{z},\mathbf{r}_c)\big)}{\sum_{c'}\exp\big(-d(\mathbf{z},\mathbf{r}_{c'})\big)}
$$

**怎么推出来（两条路，殊途同归）**

**路 A：从 softmax 出发。** 分数取 $s_c=-d_c$，代进 F-09 即得。

**路 B：从高斯假设出发。** 设每个类的特征服从各向同性高斯 $\mathbf{z}\mid y=c\sim\mathcal{N}(\mathbf{r}_c,\sigma^2 I)$，则

$$
p(y=c\mid\mathbf{z})=\frac{p(\mathbf{z}\mid c)p(c)}{\sum_{c'}p(\mathbf{z}\mid c')p(c')}
=\frac{\exp\!\big(-\|\mathbf{z}-\mathbf{r}_c\|^2/2\sigma^2\big)}{\sum_{c'}\exp\!\big(-\|\mathbf{z}-\mathbf{r}_{c'}\|^2/2\sigma^2\big)}
$$

（$p(c)$ 取均匀，且分子分母的 $\exp(-\|\mathbf{z}\|^2/2\sigma^2)$ 约掉。）这正是**取 $d=\|\cdot\|^2$ 且 $T=2\sigma^2$ 的 softmax**。

**这条等价关系很重要**：它解释了为什么原型网络"取负平方距离"不是拍脑袋——**它等价于假设"每类是一个等方差的球状高斯"**。于是立刻能推出它失效的场景：类内协方差不等（→ 该用马氏 F-03）或类内多峰（→ 该用多原型 F-08(d)）。

**谁用、怎么改**

| 论文 | 形式 | 隐含假设 | 对应失效场景 |
| :-- | :-- | :-- | :-- |
| [[073 Prototypical Networks for Few-shot Learn]] | $-d^2$ | 等方差球状高斯 | 类内方差差异大 |
| [[030 基于度量的小样本分类方法研究综述]] | $\boxed{p\propto\exp(-d_\theta)}$ | 综述统一框架 | 综述用它把 20+ 方法收进一个式子 |
| [[031 基于深度元学习的小样本图像分类研究综述]] | $\mathrm{softmax}(-d(f_\phi(x),\mathbf{r}_c))$ | 同上 | 三条技术线的公共出口 |
| [[062 Dual Adaptive Representation Alignment f\|062 Dual Adaptive Repres]] | $-d$（非平方） | 拉普拉斯型 | 更抗离群 |
| [[028 基于度量元学习的小样本绝缘子缺陷图像分类]] | $-d_{\mathbf{M}}$ | 各向异性高斯 | 需估 $\mathbf{M}$ |

**什么时候坏**

- 支持集里**没有**某个类时，分母缺项，概率被系统性高估。
- 类内多峰（一个类有好几种典型外观）时，单原型必然把概率摊平，所有类都低置信 → 需要多原型 + F-08(d)。

---

## 横向对照

| 你的问题 | 去哪条 |
| :-- | :-- |
| 分数怎么变概率 | F-09 |
| 概率太尖/太平 | F-10 |
| 二分类、多标签 | F-11 |
| 想让各类"独立判定" | F-12 |
| 为什么度量方法都写 $\exp(-d)$ | F-13（含高斯等价） |
| 熵、交叉熵、KL 怎么接上去 | [[ƒ03 损失函数]] |

## 关联

- 原理：[[04 信息论与 softmax]]
- 上游：[[ƒ01 距离与相似度]] F-08
- 下游：[[ƒ03 损失函数]] F-14 交叉熵
