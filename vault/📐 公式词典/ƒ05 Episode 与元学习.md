---
type: index
title: "ƒ05 Episode 与元学习"
tags: [formula-dict, meta-learning]
cssclasses: [paper-card]
---

# ƒ05 Episode 与元学习

> [!abstract] 这一册收什么
> "怎么把训练过程本身伪装成小样本任务"，以及 MAML 那条二阶梯度链。15 个公式块命中 episode，8 个命中 MAML。
> 原理在 [[07 学习范式工具#一、Episode：小样本为什么必须"重新采样"]] 与 [[05 最优化#八、二阶梯度：MAML 为什么要绕开它]]。

---

### F-29 Episode（任务）的形式化

$$
\mathcal{T}=\big(\mathcal{S},\mathcal{Q}\big),\quad
\mathcal{S}=\{(x_i,y_i)\}_{i=1}^{NK},\quad
\mathcal{Q}=\{(x_j,y_j)\}_{j=1}^{NQ}
$$

**怎么推出来（它到底在解决什么）**

1. 普通训练：在**一个固定**类别集上学一个分类器，测试时用同一批类别。
2. 小样本测试：测试的是**没见过的类别**。这两件事的"数据分布"根本不同。
3. 解法：让训练时的每个"批次"也变成"$N$ 个新类、每类 $K$ 个样本"的小任务，与测试形式完全一致。
4. 一个 episode = 从大类里随机抽 $N$ 类 → 每类抽 $K+Q$ 个样本 → 前 $K$ 个当支持集、后 $Q$ 个当查询集。
5. **随机抽**是关键：每轮抽到的类别组合都不同，模型见到的是"任务"而不是"类别"。

**它在数学上估计什么**

$$
\min_\phi\ \mathbb{E}_{\mathcal{T}\sim p(\mathcal{T})}\Big[\mathcal{L}_{\mathcal{T}}\big(f_\phi\big)\Big]
$$

即"在任务分布上的期望损失"。普通训练是 $\mathbb{E}_{(x,y)\sim p_{\text{data}}}[\ell]$，**求期望的对象从"样本"变成了"任务"**。这一句是元学习与普通学习的唯一根本区别。

**谁用、怎么改**

| 论文 | 形式 | 改动 | 为什么 |
| :-- | :-- | :-- | :-- |
| [[028 基于度量元学习的小样本绝缘子缺陷图像分类]] | $\mathcal{T}=(\mathcal{S},\mathcal{Q})$ 标准采样 | 基准 | 工业缺陷类别多、每类少，天然适合 |
| [[073 Prototypical Networks for Few-shot Learn]] | 同，$NQ=15$ | 查询集更大 | 梯度估计更稳 |
| [[072 Model-Agnostic Meta-Learning for Fast Ad\|072 Model-Agnostic Meta-]] | $\mathcal{T}_i$ 上做内层/外层 | 任务还要能"适应" | MAML 不只前向，还要在任务内更新参数 |
| [[024 基于图的元学习的小样本虚假评论检测算法]] | 任务 = 一种"关系类型" $r$ | **任务定义变了** | 图数据里"一个任务"是一类关系，不是一组类别 |
| [[074 A CLOSER LOOK AT FEW-SHOT CLASSIFICATION\|074 A CLOSER LOOK AT FEW]] | 跨域 episode（源域训练、目标域测试） | 任务分布**故意不同** | 同分布采样会高估性能，掩盖真实退化 |

**什么时候坏**

- **类别采样不均衡**：真实场景类别频次差异大，均匀采样会高估性能。
- **$N$、$K$ 与部署不一致**：训练 5-way 5-shot、部署 20-way 1-shot，性能必然掉。[[074 A CLOSER LOOK AT FEW-SHOT CLASSIFICATION|074 A CLOSER LOOK AT FEW]] 专门讨论过这个"设定敏感性"。
- **任务分布太窄**：只在少数几个大类上采样，学到的"泛化"是假的。

---

### F-30 元目标（外层的期望）

$$
\min_\theta\ \mathbb{E}_{\mathcal{T}\sim p(\mathcal{T})}\Big[\mathcal{L}_{\mathcal{T}}\big(f_{\theta'(\mathcal{T})}\big)\Big]
$$

**怎么推出来**

1. 先承认：模型要在**新任务上**表现好，不是在训练任务上。
2. 所以优化目标必须是"任务分布上的期望"，而不是"训练集上的经验风险"。
3. 注意 $\theta'$ 上带 $(\mathcal{T})$：**每个任务适应后的参数都不一样**，外层要对这些各自适应后的表现求平均。
4. 期望算不了 → 用小批量任务（几个 episode）估计。这就是"meta-batch"。

**和 F-29 末式的关系**：F-29 是"度量式方法"的外层（$\theta'=\phi$，不adapt）；F-30 是"优化式方法"的外层（$\theta'$ 由内层算出来）。**差值就在 $\theta'$ 有没有依赖 $\mathcal{T}$。**

**谁用**：[[072 Model-Agnostic Meta-Learning for Fast Ad|072 Model-Agnostic Meta-]]（$\theta'$ 由一步梯度给出）、[[023 基于元学习的小样本漏洞检测模型]]（两层 MAML）、[[031 基于深度元学习的小样本图像分类研究综述]]（把三条技术线都写成这个形状）、[[071 Task-Adaptive Prompted Transformer for C|071 Task-Adaptive Prompt]]（$\theta'$ = 提示参数）。

**什么时候坏**：任务数太少时，期望的估计方差极大，外层梯度噪声爆炸。

---

### F-31 MAML 内层：任务内的一步适应

$$
\theta_i'=\theta-\alpha\nabla_\theta\mathcal{L}_{\mathcal{T}_i}\big(f_\theta\big)
$$

**怎么推出来**

1. 拿到任务 $\mathcal{T}_i$ 的支持集，算损失 $\mathcal{L}_{\mathcal{T}_i}(f_\theta)$。
2. 沿梯度走一步（可能多步）：$\theta\to\theta-\alpha\nabla\mathcal{L}$。
3. 关键：**只走一步（或很少几步）**。走太多就变成"从头训练"，那就不是"学一个好的起点"了。
4. $\alpha$ 是内层学习率，通常固定或单独学。

**MAML 的核心主张**：不学"一个能分类的模型"，而是学"**一个稍微调一下就能适应新任务的初始化**"。这个初始化要落在"所有任务的最优参数附近"——一个多任务的"公共盆地"。

**谁用、怎么改**

| 论文 | 形式 | 改动 | 为什么 |
| :-- | :-- | :-- | :-- |
| [[072 Model-Agnostic Meta-Learning for Fast Ad\|072 Model-Agnostic Meta-]] | 一步梯度 | 基准 | 步数少 = 计算省 + 不易过拟合 |
| [[023 基于元学习的小样本漏洞检测模型]] | 两层 MAML，内层多步 | 内层步数 ↑ | 代码语义空间复杂，一步不够 |
| [[024 基于图的元学习的小样本虚假评论检测算法]] | $\theta_r'=\theta-\alpha\nabla\mathcal{L}_{\text{sup}}(r)$ | 按**关系类型** $r$ 适应 | 图里每个任务是一种关系 |
| [[15 Pain Assessment]] | $\theta_s=\theta_0+\Delta_s$ | 用"增量"表示适应 | 增量形式便于加正则/低秩约束 |

**什么时候坏**

- $\alpha$ 太大 → 内层一步跨过头，外层学到的初始化无意义。
- 内层步数 >5 时二阶梯度代价暴涨（见 F-32）。
- 任务之间**差异极大**时（有的任务是图像、有的是文本），不存在"公共盆地"，MAML 退化。

---

### F-32 MAML 外层：元梯度里的 Hessian

$$
\frac{\partial\mathcal{L}_{\mathcal{T}_i}(f_{\theta_i'})}{\partial\theta}
=\underbrace{\frac{\partial\mathcal{L}_{\mathcal{T}_i}(f_{\theta_i'})}{\partial\theta_i'}}_{\text{直接梯度}}
\cdot\underbrace{\Big(\mathbf{I}-\alpha\,\nabla^2_\theta\mathcal{L}_{\mathcal{T}_i}(f_\theta)\Big)}_{\text{适应过程的 Jacobian}}
$$

**怎么推出来**

1. 外层要对 $\theta$ 求导，但损失是在 $\theta_i'$ 上算的，而 $\theta_i'=\theta-\alpha\nabla_\theta\mathcal{L}$ **本身依赖 $\theta$**（两次依赖）。
2. 用链式法则（[[01 微积分与梯度#四、链式法则：整个深度学习的地基]]）：外层梯度 = 对 $\theta_i'$ 的偏导 × $\theta_i'$ 对 $\theta$ 的偏导。
3. 第二项：$\frac{\partial}{\partial\theta}\big(\theta-\alpha\nabla_\theta\mathcal{L}\big)=\mathbf{I}-\alpha\nabla^2_\theta\mathcal{L}$。
4. 那个 $\nabla^2$ 就是 **Hessian**（二阶导矩阵，见 [[01 微积分与梯度#五、Jacobian 与 Hessian：把导数推广到向量和二阶]]）。
5. **为什么贵**：参数量 $P$ 时 Hessian 是 $P\times P$，显存和计算都不可接受。这就是"一阶近似"存在的理由。

**直觉读法**：括号里那一项是在说"**适应过程本身会被修正**"。如果内层把参数拉得离 $\theta$ 很远，Hessian 项就大，外层就会考虑"别让内层跑太远"。一阶近似把这个修正丢掉，只保留"直接梯度"。

**谁用**：[[072 Model-Agnostic Meta-Learning for Fast Ad|072 Model-Agnostic Meta-]]（原文推了这一项并给出近似）、[[023 基于元学习的小样本漏洞检测模型]]（两层 MAML 实现）。

**什么时候坏**：$\alpha$ 大或损失曲率大时，$\mathbf{I}-\alpha\nabla^2$ 的特征值可能变负 → 元梯度方向翻转 → 训练发散。这就是 [[05 最优化#二、梯度下降：最朴素的找最低点]] 里"$\eta>2/\lambda_{\max}$ 就发散"的同一件事，只不过发生在**元层面**。

---

### F-33 FOMAML：扔掉 Hessian

$$
\frac{\partial\mathcal{L}_{\mathcal{T}_i}(f_{\theta_i'})}{\partial\theta}\ \approx\
\frac{\partial\mathcal{L}_{\mathcal{T}_i}(f_{\theta_i'})}{\partial\theta_i'}
$$

**怎么推出来**

直接把 F-32 里的括号当成 $\mathbf{I}$（理由是 $\alpha$ 小、Hessian 项是 $O(\alpha)$）。

**代价与收益**

| 项 | FOMAML | 完整 MAML |
| :-- | :-- | :-- |
| 计算量 | 与普通训练相同 | 多一次反向传播（约 1.3~2×） |
| 显存 | 不需要保存计算图 | 需保存内层计算图 |
| 精度 | 通常差 1~3 个点 | 更好 |

**为什么"扔掉还能work"**：一阶近似保留了"往正确方向调初始化"这个主信号，丢掉的只是"别跑太远"的修正项。实践中内层步数少、$\alpha$ 小时，这个修正本来就小。

**谁用**：[[072 Model-Agnostic Meta-Learning for Fast Ad|072 Model-Agnostic Meta-]]（原文提出 FOMAML 作为实用版本）、[[031 基于深度元学习的小样本图像分类研究综述]]（把它归为"优化式"的一个折中）。

---

### F-34 三条技术线的统一写法（综述视角）

$$
f_\omega(\cdot;\mathcal{S})=
\begin{cases}
f_{\theta-\alpha\nabla_\theta\mathcal{L}_{\mathcal{T}}}(\cdot) & \text{优化式（MAML）}\\[4pt]
\mathrm{softmax}\big(-d(f_\phi(x),\mathbf{r}_c)\big) & \text{度量式（ProtoNet）}\\[4pt]
g_\omega\big(x,\mathcal{S}\big) & \text{模型式（匹配网络 / 记忆）}
\end{cases}
$$

**怎么推出来**：三者的区别就在"**支持集 $\mathcal{S}$ 怎么进入预测函数**"这一个位置：

| 线 | $\mathcal{S}$ 进入的位置 | 参数怎么变 |
| :-- | :-- | :-- |
| 优化式 | 进**参数**（$\theta\to\theta'$） | 每个任务参数都不同 |
| 度量式 | 进**类表示**（$\mathbf{r}_c$ 由 $\mathcal{S}$ 算） | 参数 $\phi$ 不变，只算表示 |
| 模型式 | 进**输入**（$\mathcal{S}$ 作为额外输入喂进网络） | 参数不变，前向时看支持集 |

**这张表是全库最有用的对照表之一**：看到任何新论文，先问"$\mathcal{S}$ 从哪个口进去"，就能定位它属于哪条线、和谁可比。

**谁用**：[[031 基于深度元学习的小样本图像分类研究综述]]、[[030 基于度量的小样本分类方法研究综述]]、[[053 基于度量学习的小样本学习研究]]。

**综述的核心判断**（[[031 基于深度元学习的小样本图像分类研究综述]] 第 3 节）：

$$
\mathbb{E}_{p^{\text{test}}}\big[\ell\big]\ \gg\ \mathbb{E}_{p^{\text{train}}}\big[\ell\big]
$$

即"同分布报告的性能"远高于"跨分布的真实性能"。这句话是在提醒：三条线的比较，只有在**同一跨域设定**下才公平。

---

## 横向对照

| 你的问题 | 去哪条 |
| :-- | :-- |
| 训练怎么组织成小样本形式 | F-29 |
| 优化目标为什么是"期望任务损失" | F-30 |
| MAML 内层一步怎么来的 | F-31 |
| 为什么 MAML 要算二阶导 | F-32 |
| 怎么省掉二阶导 | F-33 |
| 我看到的论文属于哪条线 | F-34 |

## 关联

- 原理：[[07 学习范式工具#一、Episode：小样本为什么必须"重新采样"]]、[[05 最优化#八、二阶梯度：MAML 为什么要绕开它]]
- 类表示：[[ƒ04 原型与类表示]]
- 泛化界：[[ƒ07 泛化与误差分解]]
