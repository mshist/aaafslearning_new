---
type: paper
title: "Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks"
short: "Model-Agnostic Meta-Lear"
authors: ["Chelsea Finn", "Pieter Abbeel", "Sergey Levine"]
year: 2017
venue: "ICML 2017"
arxiv: "1703.03400"
doi: ""
status: published
method_family: "Optimization-based"
application: []
tags: [paper, import]
cssclasses: [paper-card]
key_finding: "学习一个对任意梯度模型适用的初始化，少量梯度步即可适配新任务"
source_file: "科研/第七周/Model-agnostic meta-learning for fast adaptation of deepnetworks.pdf"
import_batch: "小样本学习论文"
text_chars: 54862
created: 2026-11-29
read_status: "未读"
core_method: "学一个「好的初始化」$\theta$，使新任务上少量梯度步即可适应"
---
# Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks

> [!abstract] 一句话结论
> 学习一个对任意梯度模型适用的初始化，少量梯度步即可适配新任务
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Chelsea Finn / Pieter Abbeel / Sergey Levine |
| 出处 | ICML 2017 · arXiv:1703.03400 · 2017 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | — |
| 原件 | [[_attachments/小样本学习论文/科研/第七周/Model-agnostic meta-learning for fast adaptation of deepnetworks.pdf\|打开原件]] |
| 全文 | [[正文 · 072 Model-Agnostic Meta-Learning for Fast Ad]] |
| 原始目录 | 科研/第七周 |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/第七周/Model-agnostic meta-learning for fast adaptation of deepnetworks.pdf#height=850]]

## 方法要点

- 学一个「好的初始化」$\theta$，使新任务上少量梯度步即可适应
- 目标函数是「适应后的损失」对初始化求导（二阶；一阶近似即 FOMAML）
- 模型无关：分类、回归、强化学习同一套框架

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 3 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\theta_i'=\theta-\alpha\nabla_\theta\mathcal{L}_{\mathcal{T}_i}$ | 内层适应 | [[ƒ05 Episode 与元学习#F-31 MAML 内层：任务内的一步适应\|F-31]] |
> | 2 | $\nabla_\theta\mathcal{L}=\nabla_{\theta'}\mathcal{L}(\mathbf{I}-\alpha\nabla^2\mathcal{L})$ | 外层元梯度（含 Hessian） | [[ƒ05 Episode 与元学习#F-32 MAML 外层：元梯度里的 Hessian\|F-32]] |
> | 3 | $\nabla_\theta\approx\nabla_{\theta'}$ | 一阶近似 FOMAML | [[ƒ05 Episode 与元学习#F-33 FOMAML：扔掉 Hessian\|F-33]] |

### 1. 设定

任务分布 $p(\mathcal{T})$。每个任务 $\mathcal{T}_i$ 有支持集 $\mathcal{S}_i$、查询集 $\mathcal{Q}_i$，损失 $\mathcal{L}_{\mathcal{T}_i}$。目标是学一个**初始化** $\theta$，使它在任一任务上走少量梯度步就变好。

### 2. 内层：任务内适应

$$
\theta_i'=\theta-\alpha\nabla_\theta\mathcal{L}_{\mathcal{T}_i}\big(f_\theta\big)
$$

这一步不是训练，是"模拟部署时的微调"。

### 3. 外层：对初始化求元梯度

$$
\min_\theta\;\sum_{\mathcal{T}_i\sim p(\mathcal{T})}\mathcal{L}_{\mathcal{T}_i}\big(f_{\theta_i'}\big)
$$

关键是对 $\theta$ 求导时，$\theta_i'$ 里含有 $\theta$：

$$
\frac{\partial\mathcal{L}_{\mathcal{T}_i}(f_{\theta_i'})}{\partial\theta}
=\frac{\partial\mathcal{L}_{\mathcal{T}_i}(f_{\theta_i'})}{\partial\theta_i'}\cdot\frac{\partial\theta_i'}{\partial\theta}
=\frac{\partial\mathcal{L}_{\mathcal{T}_i}(f_{\theta_i'})}{\partial\theta_i'}\left(I-\alpha\nabla^2_\theta\mathcal{L}_{\mathcal{T}_i}(f_\theta)\right)
$$

### 4. 一阶近似（FOMAML）

丢掉 Hessian 项 $I-\alpha\nabla^2$，只保留

$$
\frac{\partial\mathcal{L}_{\mathcal{T}_i}(f_{\theta_i'})}{\partial\theta}\approx\frac{\partial\mathcal{L}_{\mathcal{T}_i}(f_{\theta_i'})}{\partial\theta_i'}
$$

即"把适应后的参数当成新起点再算梯度"。省掉二阶导后计算量降到与普通训练同级，实践中精度损失很小——这是 MAML 能被广泛复现的主因。

### 5. 为什么"学初始化"有效

若各任务的梯度方向高度相关，则存在一个 $\theta$ 到所有任务最优解的距离都很近。MAML 找的就是这个"中枢点"：适应步 $\alpha\nabla\mathcal{L}$ 相当于沿任务梯度方向走一小步，而外层不断调整 $\theta$ 使这一步"一步到位"。极端情形下 $\alpha\to$ 任务最优步长时，MAML 退化为"学一个多任务平均解"。

> [!warning] 推导的边界
> ① 二阶项在损失非平滑（BN、大 lr）时不可忽略，此时 FOMAML 会明显掉点；② 元过拟合：任务数少时外层直接记住任务，跨域立刻失效；③ 梯度步数固定为 1–5，步数多则二阶链式展开爆炸。
>
> 证据：算法框架、FOMAML 为原论文标准内容〔原文〕；"学中枢点"的几何解释为推导〔推断〕。

## 摘要（原文）

We propose an algorithm for meta-learning that is model-agnostic, in the sense that it is com- patible with any model trained with gradient de- scent and applicable to a variety of different learning problems, including classiﬁcation, re- gression, and reinforcement learning. The goal of meta-learning is to train a model on a vari- ety of learning tasks, such that it can solve new learning tasks using only a small number of train- ing samples. In our approach, the parameters of the model are explicitly trained such that a small number of gradient steps with a small amount of training data from a new task will produce good generalization performance on that task. In effect, our method trains the model to be easy to ﬁne-tune. We demonstrate that this approach leads to state-of-the-art performance on two few- shot image classiﬁcation benchmarks, produces good results on few-shot regression, and acceler- ates ﬁne-tuning for policy gradient reinforcement learning with neural network policies.

## 关键词（原文）

—

## 我的笔记

## 关联

- 技术路线：[[Optimization-based 优化基础]]
- 应用领域：—
- 同批次：[[导入总表 2026-11-29]]

## 溯源

- 原件路径：`D:\小样本学习论文` → 已归档至 `_attachments/小样本学习论文/科研/第八周/1703.03400v3.pdf`
- 全文抽取：[[正文 · 072 Model-Agnostic Meta-Learning for Fast Ad]]（54862 字）