---
type: note
title: "ProKeR 精读笔记"
paper: "[[080 ProKeR A Kernel Perspective on Few-Shot]]"
tags: [note, paper/proker, method/kernel, few-shot, vlm]
venue: "CVPR 2025, pp. 25092-25102"
arxiv: "2501.11175"
created: 2026-11-29
---

# ProKeR 精读笔记

> [!abstract] 一句话
> Tip-Adapter 那类"缓存"方法的本质是 **Nadaraya-Watson 核回归**——一种局部非参数估计，天生带边界偏差、且看不到全局结构。ProKeR 把它抬进 RKHS 加近端正则，得到一个**有闭式解**的全局适配器，免训练条件下 11 个数据集平均比 Tip-Adapter 高约 4 个点。

## 0 为什么先读这一篇

- 它是"免训练适配"这条线的**理论化转折点**：把一堆经验技巧（缓存、α、β、RFF）收进一个可推导的框架。
- 它给了一个罕见的**双协议对照**（Table 1 超参迁移 / Table 2 测试集调参），两个协议下排名会翻转——这正是你想做的"评测协议"问题的现成证据。
- 它是你现在手上这批论文里**唯一带完整数学推导**的，读完能补齐"为什么核方法有效"这一块。

---

## 1 问题：Tip-Adapter 到底在算什么

记查询特征 $x \in \mathbb{R}^D$，支持集特征 $S \in \mathbb{R}^{NK \times D}$，one-hot 标签 $L \in \mathbb{R}^{NK \times N}$，文本原型 $W_{clip} \in \mathbb{R}^{D \times N}$，零样本预测 $f_{clip}(x) = xW_{clip}$。

Tip-Adapter 的预测是：

$$
\phi_{Tip}(x) = f_{clip}(x) + \alpha \exp\left(-\beta(1 - xS^\top)\right)L \tag{1}
$$

因为 CLIP 特征已归一化（$\|x\|_2 = 1$），$1 - xS^\top = \tfrac{1}{2}\|S_i - x\|_2^2$，于是 (1) 可改写成：

$$
\phi_{Tip}(x) = f_{clip}(x) + \alpha \sum_{i=1}^{NK} \exp\left(-\tfrac{\beta}{2}\|S_i - x\|_2^2\right)L_i \tag{2}
$$

**这一步是整个论文的钥匙**：右边那个 exp 项就是 RBF 核 $k_\beta(u) = (\beta/2)^D \exp(-\tfrac{\beta}{2}u)$。所以 Tip-Adapter 的第二项等价于

$$
\phi(x) = \frac{\sum_{i=1}^{NK} k_\beta(d(x,S_i)) L_i}{\sum_{i=1}^{NK} k_\beta(d(x,S_i))} \tag{3}
$$

即**支持样本标签的核加权平均**——教科书里的 Nadaraya-Watson（NW）估计器。

> [!warning] NW 的两个病
> **边界偏差（boundary bias）**：在训练样本稀疏的区域，估计会系统性偏移。
> **纯局部性**：只看 $x$ 与各 $S_i$ 的距离，完全不知道这个任务的全局几何。

---

## 2 从贝叶斯最优映射到闭式解

把少样本适配写成贝叶斯最优映射问题：

$$
R(x, \phi(x)) = \mathbb{E}_{Y|x}\left[s(Y,\phi(X))\right] + \mathcal{R}_{clip}\big|X=x \tag{4}
$$

$$
\phi(x) = \arg\min_{q\in M} R(x,q) = \arg\min_{q\in M}\int s(y,q)\,d\mu_x(y) + \mathcal{R}_{clip} \tag{5,6}
$$

用核估计替换掉对 $d\mu_x$ 的积分，得到可算的形式：

$$
\phi(x) = \arg\min_{q} \frac{1}{NK}\sum_{i=1}^{NK} k_\beta(d(x,S_i))\, s(q,L_i) + \mathcal{R}_{clip} \tag{7}
$$

取平方欧氏代价 $s(q,L_i)=\|q-L_i\|^2$、近端正则 $\mathcal{R}_{clip}=\lambda\|q-f_{clip}(x)\|^2$，直接解出**闭式解**：

$$
\phi(x) = \frac{\lambda NK}{\lambda NK + Z(x)} f_{clip}(x) + \frac{1}{\lambda NK + Z(x)} \sum_{i=1}^{NK} k_\beta(d(x,S_i))L_i \tag{8}
$$

其中 $Z(x) = \sum_i k_\beta(d(x,S_i))$。

**怎么读这个式子**：第一项是"信任 CLIP 先验"的权重，第二项是"信任缓存"的权重；当支持样本离查询很近、$Z$ 很大时，天平倒向缓存。$\lambda$ 就是这两者的开关。

> [!important] 与 Tip-Adapter 的差别
> Eq (8) 与 Tip-Adapter 只差**一个逐样本的缩放系数**（且第二项与训练集大小无关、依赖查询点）。也就是说：Tip-Adapter 是"固定比例相加"，ProKeR 的起点是"按查询点自适应加权"。

---

## 3 两条修补路线（都被否决了）

**① 局部线性回归（LLR）**：把 NW 的常数拟合换成每个查询点附近的线性拟合，专治边界偏差。

$$
\min_{\mathbf{A}} \frac{1}{NK}\sum_{i} k_\beta(d(x,S_i))\, s(\tilde{x}\mathbf{A}, L_i) + \mathcal{R}_{clip},\qquad \tilde{x}=[1\ x] \tag{9}
$$

闭式解为 $\phi(x)=\tilde{x}\mathbf{A}^{-1}\mathbf{B}$，其中 $\mathbf{A}=\tilde{S}^\top\Omega\tilde{S}+\lambda NK\,\tilde{x}^\top\tilde{x}$（$\Omega$ 为对角核权重矩阵）。**问题**：每个查询点都要解一次线性系统，慢；而且参数是局部估计的，高维下极易过拟合。

**② 全局度量（马氏距离）**：用支持集估一个精度矩阵 $\hat{\Lambda}$，把全局几何塞进核里。

$$
d(x,S_i) = \|x - S_i\|_{\hat{\Lambda}} \tag{11}
$$

**问题**：它仍然是 NW，只是把尺子换了；**没有全局正则化**，边界偏差还在。

---

## 4 ProKeR：RKHS 里的近端正则（核心）

设计上有两个决策：

1. 假设空间限制在 **RKHS** $\mathcal{H}$；
2. 用 RKHS 范数做近端正则，保证解**点态接近**基预测器 $f_{clip}$。

目标函数：

$$
\min_{\phi\in\mathcal{H}} \sum_{i=1}^{NK}\|\phi(S_i)-L_i\|_2^2 + \lambda\|\phi-f_{clip}\|_{\mathcal{H}}^2 \tag{13}
$$

解是**核岭回归（KRR）**：

$$
\phi = f_{clip} + \sum_{i=1}^{NK} k_\beta(S_i,\cdot)\,\gamma_i,\qquad
\gamma = \left(\mathbf{I} + \tfrac{1}{\lambda}k_\beta(S,S)\right)^{-1}\left(L - f_{clip}(S)\right) \tag{14}
$$

> [!tip] 为什么这个设计成立
> RKHS 范数最小 ⇒ 两个函数在**所有点上都接近**（不是只在支持点上拟合）。所以近端项既保住了零样本先验，又没有硬性约束函数形状——这是它优于"局部方法"和"纯全局方法"的原因。

---

## 5 两个工程技巧（决定它能不能落地）

**Mercer 分解 —— 不用存训练数据**。正定核可分解为 $k_\beta(x,x')=\psi_\beta(x)\psi_\beta(x')^\top$，于是

$$
\sum_{i=1}^{NK} k_\beta(S_i,x)\gamma_i = \psi_\beta(x)\left[\Psi_1,\dots,\Psi_N\right] \tag{17}
$$

原型可以**预计算**，推理时只做一次矩阵乘。

**Bochner 定理 + 随机傅里叶特征（RFF）—— 降内存**。移位不变核可写成

$$
k_\beta(x,x') = \mathbb{E}_{w\sim p(w)}\left[\psi_w(x)\psi_w(x')^\top\right],\qquad \psi(x)=\exp(ixw) \tag{18}
$$

用正交 RFF 降方差后，内存需求从 $N\times K + N\times(K+1)\times D$ 降到 $N\times(D+R)$。

---

## 6 实验：数字要分协议看

**设置**：11 个数据集（ImageNet、Caltech101、DTD、EuroSAT、FGVCAircraft、Flowers102、Food101、OxfordPets、StanfordCars、SUN397、UCF101），ResNet-50 视觉编码器；另加 ImageNet-V2 / ImageNet-Sketch 测域偏移。

| 协议 | ProKeR | Tip-Adapter | APE | GDA |
| :--- | :--- | :--- | :--- | :--- |
| **Table 1**：超参在 ImageNet 上调、迁移到其余 10 个 | **69.07**（RBF）/ **69.72**（Polynomial） | 65.12 | 67.03 | 67.05 |
| **Table 2**：CoOp 协议，超参在测试集上调 | 70.46 | 66.57（带 RFF） | **70.82** | 76.49 |
| **Table 3**：16 shot 域偏移（ImageNet→V2/Sketch/-A/-R 平均） | **48.10** | 47.15 | 47.15 | 45.71 |

> [!warning] 关键观察：两个协议结论相反
> 在"超参迁移"协议下 ProKeR 赢 APE 约 2 个点；在"测试集调参"协议下 ProKeR **反而输给 APE**（70.46 vs 70.82），更是被 GDA（76.49）拉开 6 个点。
> **这不是方法问题，是协议问题。**同一种方法，换个调参来源，排名就翻——这正是"评测协议"值得单独做一篇论文的直接证据。

**核消融（16 shot，CoOp 协议）**：RBF 76.75 > Polynomial 76.61 > Epanechnikov 74.43 > Linear 72.34。说明"核的选择"比"正则强度"更影响上限。

**Backbone（16 shot，ImageNet）**：ViT-B/16 73.25 > ViT-B/32 68.12 > ResNet-101 67.39 > ResNet-50 64.45。**换 backbone 带来的提升（+9 点）远大于换方法（+1 点）**——这又一次印证"公平对比"的重要性。

**运行时间（ImageNet 16 shot，RTX A6000）**：CoOp ~17h（训练）｜CLIP-Adapter ~40min｜CrossModal-LP / Standard LP ~3min｜Tip-Adapter ~7min｜APE 24.6s｜GDA 1.6s｜**ProKeR 4.7s（带 RFF 4.2s）**。

---

## 7 局限

**论文自己承认的**：全局方法在复杂数据上可能不够灵活；未来要把局部与全局结合；正则项、核、带宽三者如何选，没有理论指导。

**我补的三条**：

1. **没有统计显著性**。11 个数据集报了平均值，但没有种子数、没有方差、没有逐数据集的标准差，也没做配对检验。以"平均高 4 个点"当结论，说服力不足。
2. **超参敏感性未量化**。$\lambda$、$\beta$、$R$ 三个超参，只给了单点结果，没有敏感性曲线。而这恰恰决定了它在真实场景能不能用。
3. **"训练-free"的边界模糊**。training-based 版本（ProKeR + CLAP）也报了，但它和免训练版的差异只有 0.66 个点（70.73 vs 70.46 附近），说明"免训练"在这里更多是卖点而非本质优势。

---

## 8 我能借什么（三个可做的方向）

1. **协议敏感性实验**：把 Table 1 与 Table 2 的排名翻转量化出来——同一批方法，在"迁移超参 / 测试集调参 / 验证集调参"三种协议下排名变化多大。这是最省力、最容易出结论的一篇。
2. **$\lambda$ 与 shot 数的关系**：现在 $\lambda$ 固定在 ImageNet 上选定，但最优 $\lambda$ 显然应随 $K$ 变化。画 $\lambda^*(K)$ 曲线，几乎没人做过。
3. **RFF 的 $R$ 与精度/内存的权衡曲线**：论文只给了一个 $R$。把它扫成曲线，直接对应"端侧部署"场景。

---

## 9 三句话讲给导师听

1. ProKeR 把 Tip-Adapter 解释成 NW 核回归，指出它只有局部性、没有全局正则，然后用 RKHS 近端正则 + KRR 闭式解补上，免训练下 11 个数据集平均高 4 点。
2. 它最有价值的不是方法，是**它自己暴露了协议问题**：换一种超参来源，它的排名就从第一掉到第三。
3. 我们可以顺着这个裂缝做"协议敏感性"的实证研究，不需要新算法，只需要统一设置重跑。

---

## 关联

- 直接前作：[[077 Tip-Adapter Training-free Adaption of CLIP]]
- 同批导入：[[076 Conditional Prompt Learning]]、[[078 MaPLe Multi-modal Prompt Learning]]、[[079 Learning to Prompt for Vision-Language]]
- 技术路线：[[Optimization-based 优化基础]]、[[Metric-based 度量学习]]
- 概念：[[原型网络 Prototypical Networks]]、[[k-近邻分类]]、[[泛化理论]]、[[参数高效微调 PEFT]]
