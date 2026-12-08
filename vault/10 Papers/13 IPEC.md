---
type: paper
title: "IPEC: Test-Time Incremental Prototype Enhancement Classifier for Few-Shot Learning"
short: "IPEC"
authors: ["Wenwen Liao", "Hang Ruan", "Jianbo Yu", "Xiaofeng Yang", "Qingchao Jiang", "Xuefeng Yan"]
year: 2026
venue: arXiv
arxiv: "2601.11669"
doi: ""
status: preprint
method_family: "Metric-based"
application: []
tags: [paper, method/metric-based]
cssclasses: [paper-card]
key_finding: "减少对初始支持集依赖，多个分类任务验证有效"
source_file: "科研/调研报告论文/2601.11669.pdf"
created: 2026-11-28
evidence_tier: report-unverified
read_status: "未读"
core_method: "测试时增量原型增强+双重过滤"
---
# IPEC: Test-Time Incremental Prototype Enhancement Classifier for Few-Shot Learning

> [!abstract] 一句话结论
> 减少对初始支持集依赖，多个分类任务验证有效

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Wenwen Liao / Hang Ruan / Jianbo Yu / Xiaofeng Yang / Qingchao Jiang / Xuefeng Yan |
| 出处 | arXiv · arXiv:2601.11669 · 2026 |
| 技术路线 | [[Metric-based 度量学习]] |
| 应用领域 | — |
| 报告位置 | 3 核心技术演进分析 / 3.5 持续学习与测试时适应 / 3.5.3 测试时增量原型增强 |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2601.11669.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2601.11669.pdf#height=850]]

## 方法要点

**核心方法**：测试时增量原型增强+双重过滤

Wenwen Liao等人提出的IPEC方法在测试时间通过增量原型增强分类器[13]。IPEC维护一个动态辅助集，选择性地将高置信度查询样本纳入其中，并与支持集聚合以构建更稳定的原型。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 3 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{p}_c^{(0)}=\frac1{|\mathcal{S}_c|}\sum f_\phi(x_i)$ | 初始原型（只用支持集） | [[ƒ04 原型与类表示#F-23 均值原型，以及它为什么能降噪\|F-23]] |
> | 2 | $\mathbf{p}^{(t+1)}=\frac{|\mathcal{S}|\mathbf{p}^{(0)}+\lambda\sum w\mathbf{z}}{|\mathcal{S}|+\lambda\sum w}$ | 用查询样本迭代修正原型 | [[ƒ04 原型与类表示#F-24 加权 / 迭代原型（用查询样本反过来修正原型）\|F-24]] |
> | 3 | $\Vert\mathbf{p}^{(t+1)}-\mathbf{p}^{(t)}\Vert\propto\frac{1}{|\mathcal{S}|+\lambda|\mathcal{M}|}$ | 收敛速度从哪来 | [[ƒ04 原型与类表示#F-24 加权 / 迭代原型（用查询样本反过来修正原型）\|F-24]] |

> [!info] 读不懂先看 [[📐 数学预备]]
> 那一页把 softmax、交叉熵、距离、梯度、episode 这些工具各配了一个手算例子；这一节的每一步也都配了能自己代数字验算的例子。

> [!abstract] 这一节怎么读
> 这篇只做了一件事：**把测试时的高置信度查询样本"回收"进支持集，让原型越算越准**。
> 数学很轻——核心就是一个"加权平均"和一个"阈值判断"。重点是搞清楚**为什么这样做不会崩**（伪标签的经典风险）。

### 0. 先说清要解决什么

原型网络的原型只用支持集算。但支持集只有 5 个样本时，原型很不稳（[[ƒ04 原型与类表示#F-23 均值原型，以及它为什么能降噪|取平均为什么能降噪]] 说过，方差 $\sigma^2/K$）。

而测试时你手里有一大批**查询样本**——它们没标签，但很多其实很好判断（离某个原型很远/很近）。

IPEC 的想法：

> **凡是模型很有把握的查询样本，就当作"准标签"收进一个辅助集，和原支持集一起重算原型。**

这叫**测试时自适应（test-time adaptation）**，也叫转导式（transductive）推理——**利用了"查询集是批量给的"这个事实**。

### 1. 记号表

| 符号 | 读法 | 含义 |
| :-- | :-- | :-- |
| $\mathcal{S}$ | S | 原始支持集 |
| $\mathbf{p}_c^{(0)}$ | p-c 零 | **初始原型**，由支持集算出（$t=0$） |
| $\mathcal{A}_c$ | A-c | 第 $c$ 类的**辅助集**，存被回收的查询样本 |
| $\mathbf{z}$ | z | 一个查询样本的嵌入 |
| $p_c(\mathbf{z})$ | — | 模型判 $\mathbf{z}$ 属于第 $c$ 类的概率 |
| $\tau_{\text{conf}}$ | tau-conf | **置信度阈值**：多确定才允许回收 |
| $\tau_{\text{dist}}$ | tau-dist | **距离阈值**：离原型太远就不收 |
| $\lambda$ | lambda | 辅助样本的权重（控制"信多少"） |

### 2. 第一步：初始原型（和原型网络一样）

$$
\mathbf{p}_c^{(0)}=\frac{1}{|\mathcal{S}_c|}\sum_{(x_i,y_i)\in\mathcal{S}_c}f_\phi(x_i)
$$

**这一步在干什么**：老规矩，$K$ 个样本取均值。这是后面所有更新的"锚点"。

**为什么要留锚点**：如果完全用伪标签更新，一旦早期判断错了，原型会越飘越远（**误差累积**）。保留初始原型，等于给了一个"不许跑太远"的约束。

### 3. 第二步：判断哪些查询样本"值得收"

两个条件**同时**满足才收：

$$
\text{回收条件：}\quad \max_c p_c(\mathbf{z})>\tau_{\text{conf}}
\quad\text{且}\quad
\min_c\|\mathbf{z}-\mathbf{p}_c^{(0)}\|<\tau_{\text{dist}}
$$

**这两个条件分别在防什么**：

| 条件 | 防的问题 | 举例 |
| :-- | :-- | :-- |
| 置信度 $>\tau_{\text{conf}}$ | 模型自己都拿不准的，收进去就是投毒 | $p=[0.4,0.35,0.25]$，虽然 top-1 是 A，但明显不可信 |
| 距离 $<\tau_{\text{dist}}$ | 模型**过度自信**的分布外样本 | 一张完全不像任何类的图，softmax 仍可能给出 0.99（因为 softmax 只做相对比较，不看绝对距离） |

> [!tip] 为什么"距离"这一条不可省
> softmax 是**归一化**的：即使所有距离都很大（样本跟谁都不像），它照样会挑一个最大的给高分。
> 所以**只看置信度会被"自信的胡说"骗**。加上绝对距离约束，才拦得住。

### 4. 第三步：更新原型——加权平均

$$
\mathbf{p}_c^{(t+1)}
=\frac{|\mathcal{S}_c|\,\mathbf{p}_c^{(0)}+\lambda\sum_{\mathbf{z}\in\mathcal{A}_c^{(t)}}\mathbf{z}}
{|\mathcal{S}_c|+\lambda\,|\mathcal{A}_c^{(t)}|}
$$

**这个式子在说什么**：把"原支持集贡献"和"辅助集贡献"加权合并。分子是加权总和的"力矩"，分母是总权重——**这就是加权重心**。

**手算一遍**。设 $K=3$，$\mathbf{p}_A^{(0)}=(1,1)$，回收了 2 个查询样本 $(1.5,1.0)$ 和 $(1.0,1.5)$，取 $\lambda=1$：

$$
\mathbf{p}_A^{(1)}
=\frac{3(1,1)+(1.5,1.0)+(1.0,1.5)}{3+2}
=\frac{(3,3)+(2.5,2.5)}{5}
=\frac{(5.5,5.5)}{5}
=(1.1,\ 1.1)
$$

原型从 $(1,1)$ 移到了 $(1.1,1.1)$——朝新增样本的方向挪了一点，但**没有跳过去**（因为 3 个原始样本还在拉）。

#### $\lambda$ 在控制什么

- $\lambda=1$：辅助样本和原始样本**等权**。辅助集越大，原型越偏向它。
- $\lambda<1$：不完全信任伪标签，**保守更新**。
- $\lambda\to0$：退化成不更新（等于原型网络）。

**这本质上是一个"信任系数"**：你有多相信自己的伪标签。样本少时该取小，样本多、模型可靠时可取大。

### 5. 第四步：迭代，以及为什么它会收敛

回收 → 更新原型 → 用新原型重新判断 → 再回收……这就是"增量"。

既然原型在变，判断也会变，会不会**越滚越错**？有三个机制在抑制：

**① 辅助集只增不减（或缓慢淘汰）。** 每轮只收"新达标的"，避免来回震荡。

**② 更新是收缩的。** 注意分母 $|\mathcal{S}_c|+\lambda|\mathcal{A}_c|$ 随回收数增长，**每新增一个样本对原型的推动越来越小**。数学上：

$$
\|\mathbf{p}^{(t+1)}-\mathbf{p}^{(t)}\|\ \propto\ \frac{1}{|\mathcal{S}_c|+\lambda|\mathcal{A}_c^{(t)}|}\ \xrightarrow[\ t\to\infty\ ]{}\ 0
$$

**步长自动衰减**，所以不会无限震荡——这是它稳定的关键。

**③ 初始原型的锚定。** 上面的分子里始终含 $|\mathcal{S}_c|\mathbf{p}^{(0)}$，**永远不会被完全覆盖**。

> [!note] 一个必须承认的理论缺口
> 上述机制保证"不会爆炸"，但**不保证"收敛到正确答案"**。
> 如果初始原型就偏了，高置信度样本会围绕错误原型聚集，形成**自我确认的偏差**（confirmation bias）。这是所有伪标签方法的共同软肋，IPEC 用双阈值 + 锚定来缓解，但无法根除。
> 这也是为什么论文报的是"减少对初始支持集的依赖"，而不是"完全摆脱"〔原文〕。

### 6. 落成代码

```python
protos = support_features.view(N, K, -1).mean(1)   # (N, d) 初始原型
aux = [[] for _ in range(N)]                        # 每类的辅助集

for it in range(n_rounds):
    logits = -torch.cdist(query, protos).pow(2)
    prob   = logits.softmax(-1)
    conf, pred = prob.max(-1)
    dist = torch.cdist(query, protos).min(-1).values

    keep = (conf > tau_conf) & (dist < tau_dist)    # 双阈值
    for i in keep.nonzero():
        aux[pred[i]].append(query[i])

    for c in range(N):                              # 加权重心更新
        if aux[c]:
            A = torch.stack(aux[c])
            protos[c] = (K * protos0[c] + lam * A.sum(0)) / (K + lam * len(aux[c]))
```

### 7. 它和"转导式原型"（transductive proto）的区别

| | 经典转导式（如 TIM） | IPEC |
| :-- | :-- | :-- |
| 更新方式 | 对整批查询做**全局优化**（Sinkhorn / 最小熵），一次求解 | 逐个筛选、增量加入 |
| 是否需要批量 | 需要整批一起算 | 可流式 |
| 风险 | 批量里有离群点时全局被拉偏 | 双阈值逐个挡 |

> [!warning] 推导的边界
> **① 阈值 $\tau_{\text{conf}},\tau_{\text{dist}}$ 是超参，且对结果敏感。** 太松 → 污染；太紧 → 一个都收不进来，等于没做。跨数据集通常要重调。
>
> **② 假设查询集与支持集同分布。** 若测试时分布漂移（域偏移），高置信度恰恰出现在"漂移后的错误模式"上，回收会加剧错误。
>
> **③ 类别不平衡时会偏。** 若某类查询特别多，它的辅助集会更大，原型被拉得更狠，进一步吸引更多样本——**富者愈富**。缓解办法是按类限额。
>
> **④ 需要看到整批查询。** 单张流式推理（一次只来一张）无法发挥，因为回收样本太少了。
>
> **⑤ 本篇公式为按方法描述重建。** 原文的更新式是否含类别均衡项、是否淘汰旧样本、$\lambda$ 如何设定，卡片未记录，**引用前请核对原件**。

### 证据

- 方法框架（测试时增量原型增强、动态辅助集、双阈值/双重过滤）：取自卡片方法要点〔原文〕
- 加权重心更新式、置信度与距离双条件：按"选择性伪标签"标准形式重建〔推断〕
- 步长随 $|\mathcal{A}|$ 衰减、锚定项防漂移：由上式的分母结构直接推出〔通用形式〕
- "减少对初始支持集依赖"的表述：卡片结论〔原文〕
- 手算例（$\mathbf{p}^{(1)}=(1.1,1.1)$）：本文构造，可复算〔推断，用于教学〕

## 我的笔记

> 在读这篇时记下: 它解决了什么、怎么解决的、我能不能借用。

## 关联

- 技术路线：[[Metric-based 度量学习]]
- 概念：[[原型网络 Prototypical Networks]] [[测试时适应 TTA]]
- 同路线：[[01 Good Enough Embedding]] [[04 Cross-Modal Flows]] [[17 SetFit Bug Report]] [[18 SAMPLE-SELECT]]

## 溯源

源报告：[[2024-2026 小样本学习调研报告#3.5.3 测试时增量原型增强]]
