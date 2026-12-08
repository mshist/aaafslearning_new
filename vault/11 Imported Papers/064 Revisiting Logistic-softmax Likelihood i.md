---
type: paper
title: "Revisiting Logistic-softmax Likelihood in Bayesian"
short: "Revisiting Logistic-soft"
authors: []
year: 2023
venue: "arXiv 预印本 (arXiv:2310.10379)"
arxiv: "2310.10379"
doi: ""
status: preprint
method_family: "Optimization-based"
application: []
tags: [paper, import]
cssclasses: [paper-card]
key_finding: "重新审视逻辑 softmax 似然，改进贝叶斯元学习在小样本分类中的不确定性建模"
source_file: "科研/第五周/2310.10379v2.pdf"
import_batch: "小样本学习论文"
text_chars: 65124
created: 2026-11-29
read_status: "未读"
core_method: "重设 logistic-softmax 似然：加温度参数控制先验置信水平"
---
# Revisiting Logistic-softmax Likelihood in Bayesian

> [!abstract] 一句话结论
> 重新审视逻辑 softmax 似然，改进贝叶斯元学习在小样本分类中的不确定性建模
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | — |
| 出处 | arXiv 预印本 · arXiv:2310.10379 · 2023 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | — |
| 原件 | [[_attachments/小样本学习论文/科研/第五周/2310.10379v2.pdf\|打开原件]] |
| 全文 | [[正文 · 064 Revisiting Logistic-softmax Likelihood i]] |
| 原始目录 | 科研/第五周 |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/第五周/2310.10379v2.pdf#height=850]]

## 方法要点

- 重设 logistic-softmax 似然：加温度参数控制先验置信水平
- 理论结果：softmax 是 logistic-softmax 的特例，后者诱导更大的分布族
- 把数据增强接入该似然，改善小样本分类的不确定性建模

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 3 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $p_c=e^{f_c}/\sum e^{f_k}$ | softmax | [[ƒ02 softmax 与概率化#F-09 softmax 本体，以及它为什么可以"平移不变"\|F-09]] |
> | 2 | $p(y=c)=\sigma(f_c)\prod_{k<c}(1-\sigma(f_k))$ | logistic-softmax | [[ƒ02 softmax 与概率化#F-12 logistic-softmax（有序/独立伯努利拼出来的分布）\|F-12]] |
> | 3 | $\sigma_T(u)=\sigma(u/T)$ | 温度旋钮 | [[ƒ02 softmax 与概率化#F-10 温度参数 T\|F-10]] |

### 1. 为什么用 logistic-softmax

多类高斯过程分类里，softmax 似然

$$
p(y=c\mid \mathbf{f})=\frac{e^{f_c}}{\sum_{k=1}^{C}e^{f_k}}
$$

不正则，且与 GP 先验不共轭。logistic-softmax 用"有序的伯努利序列"替代：

$$
p(y=c\mid\mathbf{f})=\sigma(f_c)\prod_{k=1}^{c-1}\big(1-\sigma(f_k)\big),\qquad \sigma(u)=\frac{1}{1+e^{-u}}
$$

它把多类问题拆成 $C$ 个独立的二分类门，条件共轭性由此而来。

### 2. 加温度

$$
\sigma_T(u)=\sigma\!\left(\frac{u}{T}\right)
$$

$T$ 控制"先验置信水平"：$T$ 大 → 各门概率趋近 0.5 → 模型更不确定；$T$ 小 → 趋近硬判决。

### 3. softmax 是特例

对 $u_c=f_c/T$ 取 $T\to 0$：$\sigma(u_c/T)\to\mathbb{1}[f_c>0]$。在 $f$ 已按大小排序的正常区域，连乘 $\prod_{k<c}(1-\mathbb 1[f_k>0])$ 只在 $c=\arg\max f$ 时取 1，其余为 0——即退化为 one-hot 的 argmax，与 $T\to0$ 的 softmax 一致：

$$
\lim_{T\to 0}\mathrm{softmax}(f/T)=\text{one-hot}(\arg\max f)
$$

这就是"softmax 是 logistic-softmax 的一个特例"的数学内容。

### 4. 更大的分布族

对固定的 $T$，logistic-softmax 诱导的分布集合严格包含 softmax 在温度缩放下的族：多一个自由参数 $T$，就能表达"整体置信度可调"的分布，而不改变类间的相对偏好。这是它能改善不确定度建模的来源。

### 5. 数据增强的接入

把增强样本 $\tilde{x}$ 视为对同一潜在 $f$ 的额外观测，似然相乘：

$$
p(\{y^{(j)}\}\mid\mathbf{f})=\prod_j p(y^{(j)}\mid\mathbf{f})
$$

因为门是独立的，连乘仍是 logistic-softmax 形式，参数不增。

> [!warning] 推导的边界
> ① logistic-softmax 的"有序"结构隐含类别顺序，类别无序时需固定一个置换，否则结果依赖排列；② 卡片指出既有工作报告过它"固有不确定性导致次优性能"，本文正是靠 $T$ 来修这一点，$T$ 估不准则问题回归；③ 上述 $T\to0$ 极限是示意，严格证明需给出排序假设。
>
> 证据："温度参数控制先验置信""softmax 是特例""更大分布族"取自摘要〔原文〕；极限推导为本文按该似然形式补出〔推断〕。

## 摘要（原文）

Meta-learning has demonstrated promising results in few-shot classification (FSC) by learning to solve new problems using prior knowledge. Bayesian methods are effective at characterizing uncertainty in FSC, which is crucial in high-risk fields. In this context, the logistic-softmax likelihood is often employed as an alternative to the softmax likelihood in multi-class Gaussian process classification due to its conditional conjugacy property. However, the theoretical property of logistic- softmax is not clear and previous research indicated that the inherent uncertainty of logistic-softmax leads to suboptimal performance. To mitigate these issues, we revisit and redesign the logistic-softmax likelihood, which enables control of the a priori confidence level through a temperature parameter. Furthermore, we theoretically and empirically show that softmax can be viewed as a special case of logistic-softmax and logistic-softmax induces a larger family of data distri- bution than softmax. Utilizing modified logistic-softmax, we integrate the data augmentation technique into the deep kernel based Gaussian process meta-learning framework, and derive an analytical mean-field approximation for task-specific updates. Our approach yields well-calibrated uncertainty estimates and achieves comparable or superior results on standard benchmark datasets. Code is publicly available at https://github.com/keanson/revisit-logistic-softmax.

## 关键词（原文）

—

## 我的笔记

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 应用领域：—
- 同批次：[[导入总表 2026-11-29]]

## 溯源

- 原件路径：`D:\小样本学习论文` → 已归档至 `_attachments/小样本学习论文/科研/第五周/2310.10379v2.pdf`
- 全文抽取：[[正文 · 064 Revisiting Logistic-softmax Likelihood i]]（65124 字）