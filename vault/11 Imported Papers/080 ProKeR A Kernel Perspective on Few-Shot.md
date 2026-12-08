---
type: paper
title: "ProKeR: A Kernel Perspective on Few-Shot Adaptation of Large Vision-Language Models"
short: "ProKeR"
authors: ["Yassir Bendou", "Amine Ouasfi", "Vincent Gripon", "Adnane Boukhayma"]
year: 2025
venue: "CVPR 2025, pp. 25092-25102"
arxiv: "2501.11175"
doi: "10.1109/CVPR52734.2025.02336"
status: published
method_family: "Optimization-based"
application: []
tags: [paper, import, inbox, kernel-method, training-free]
cssclasses: [paper-card]
key_finding: "Tip-Adapter 等价于 Nadaraya-Watson 核回归（局部非参数估计，有边界偏差）；ProKeR 在 RKHS 中加近端正则，得到闭式解的全局适配器，免训练下 11 数据集平均比 Tip-Adapter 高约 4 点。"
source_file: "收件箱/ProKeR_A_Kernel_Perspective_on_Few-Shot_Adaptation_of_Large_Vision-Language_Models.pdf"
import_batch: "2026-11-29 17:59"
text_chars: 55125
created: 2026-11-29
read_status: "读完"
core_method: "Tip-Adapter 的 $\exp(-\beta(1-xS^\top))$ 就是 RBF 核，其第二项等于 Nadaraya-Watso"
---
# ProKeR: A Kernel Perspective on Few-Shot Adaptation of Large Vision-Language Models

> [!abstract] 一句话结论
> Tip-Adapter 等价于 Nadaraya-Watson 核回归（局部非参数估计，有边界偏差）；ProKeR 在 RKHS 中加近端正则，得到闭式解的全局适配器，免训练下 11 数据集平均比 Tip-Adapter 高约 4 点。
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Yassir Bendou / Amine Ouasfi / Vincent Gripon / Adnane Boukhayma |
| 出处 | CVPR 2025, pp. 25092-25102 · arXiv:2501.11175 · 2025 |
| 技术路线 | [[Optimization-based 优化基础]] |
| 应用领域 | — |
| 原件 | [[_attachments/收件箱/ProKeR_A_Kernel_Perspective_on_Few-Shot_Adaptation_of_Large_Vision-Language_Models.pdf\|打开原件]] |
| 全文 | [[正文 · 080 ProKeR A Kernel Perspective on Few-Shot]] |
| 来源 | 收件箱/ProKeR_A_Kernel_Perspective_on_Few-Shot_Adaptation_of_Large_Vision-Language_Models.pdf |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/收件箱/ProKeR_A_Kernel_Perspective_on_Few-Shot_Adaptation_of_Large_Vision-Language_Models.pdf#height=850]]

## 方法要点

- **重新解释**：Tip-Adapter 的 $\exp(-\beta(1-xS^\top))$ 就是 RBF 核，其第二项等于 Nadaraya-Watson 核回归——局部非参数估计，有边界偏差、无全局正则。
- **贝叶斯视角**：把少样本适配写成贝叶斯最优映射，取平方代价 + 近端正则 $\lambda\|q-f_{clip}(x)\|^2$，得逐样本自适应的加权解（Eq 8），与 Tip-Adapter 只差一个缩放系数。
- **两条修补失败**：局部线性回归（LLR）治边界偏差但每点解一次线性系统、高维过拟合；马氏距离只换尺子，没解决正则缺失。
- **ProKeR**：$\min_{\phi\in\mathcal{H}}\sum\|\phi(S_i)-L_i\|^2+\lambda\|\phi-f_{clip}\|_\mathcal{H}^2$，解为核岭回归，$\gamma=(\mathbf{I}+\frac{1}{\lambda}k(S,S))^{-1}(L-f_{clip}(S))$，有闭式解。
- **工程降本**：Mercer 分解让原型可预计算；Bochner + 正交 RFF 把内存从 $N\times K+N\times(K+1)\times D$ 降到 $N\times(D+R)$。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\phi(x)=f(x)+\varphi(x)^\top(\mathbf{I}+\frac1\lambda K)^{-1}(L-f)$ | 核岭回归（贝叶斯解释） | [[ƒ09 适配与提示#F-58 核岭回归（ProKeR 的贝叶斯解释）\|F-58]] |
> | 2 | $z_{\text{cache}}=\frac{\sum k(x,S_i)L_i}{\sum k(x,S_i)}$ | 归一化缓存 | [[ƒ09 适配与提示#F-57 缓存模型（Tip-Adapter）\|F-57]] |

### 1. 起点：Tip-Adapter 是什么

Tip-Adapter 用支持集特征 $S$ 与标签 one-hot $L$ 构成缓存，输出 logits 为

$$
z(x)=f_{\text{clip}}(x)\,W+\alpha\exp\!\big(-\beta(1-xS^\top)\big)L
$$

注意 $\exp(-\beta(1-\langle x,S_i\rangle))$ 在 $\|x\|=\|S_i\|=1$ 时就是 RBF 核 $k(x,S_i)=e^{-\beta\|x-S_i\|^2/2}$（差常数因子）。于是第二项形如

$$
z_{\text{cache}}(x)=\frac{\sum_i k(x,S_i)\,L_i}{\sum_i k(x,S_i)}
$$

这正是 **Nadaraya-Watson 核回归**——局部非参数估计。

### 2. 它的两个病

**边界偏差**：NW 估计在数据支撑边缘只做单侧平均，系统性偏向内侧。一维情形下偏差为 $O(h^2)\cdot\frac{p'(x)}{p(x)}$，$p$ 在边界陡变时该项爆炸。

**无全局正则**：纯插值，没有把 $f_{\text{clip}}$ 这个强先验纳入。

### 3. 贝叶斯视角

把适配写成"在平方损失下求最优映射"，并加近端正则把它拉向 CLIP 的零样本解：

$$
\min_{\phi}\;\sum_i\big\|\phi(S_i)-L_i\big\|^2+\lambda\big\|\phi-f_{\text{clip}}\big\|_{\mathcal{H}}^2
$$

在 RKHS $\mathcal{H}$ 中求解，由表示定理 $\phi=\sum_i\alpha_i k(S_i,\cdot)+f_{\text{clip}}$，代回求导得

$$
\alpha=\Big(\mathbf{I}+\tfrac{1}{\lambda}k(S,S)\Big)^{-1}\big(L-f_{\text{clip}}(S)\big)
$$

这就是核岭回归的闭式解（原论文记作 $\gamma$，这里写作 $\alpha$ 以免与 Tip-Adapter 的标量 $\alpha$ 混淆）。与 Tip-Adapter 相比只差一个**由数据决定的缩放矩阵**，而不是固定的标量系数。

### 4. 工程化

直接算 $k(S,S)^{-1}$ 是 $O(n^3)$。用 Mercer 展开把核写成特征内积 $k(a,b)=\varphi(a)^\top\varphi(b)$，则

$$
\phi(x)=f_{\text{clip}}(x)+\varphi(x)^\top\underbrace{\big(\Phi^\top\Phi+\lambda I\big)^{-1}\Phi^\top(L-f_{\text{clip}}(S))}_{\text{可预计算}}
$$

原型部分可离线算好，推理只多一次矩阵乘。再用 Bochner 定理 + 正交随机特征把 $\varphi$ 的维数从 $n$ 降到 $R$，内存从 $O(n^2)$ 降到 $O(nR)$。

> [!warning] 推导的边界
> ① 闭式解假设损失为平方、核固定；换成交叉熵就没有闭式解；② $\lambda$ 控制"信 CLIP 还是信支持集"，$K$ 极小应取大 $\lambda$；③ 核带宽 $\beta$ 与 $\lambda$ 耦合，需联合调；④ 随机特征近似引入额外方差，$R$ 太小会抵消闭式解的优势。
>
> 证据：式与"Tip-Adapter = NW 核回归""核岭回归闭式解""Bochner 降本"均取自卡片要点，含原文式号〔原文〕；NW 边界偏差的 $O(h^2)$ 为经典结论〔通用形式〕。

## 摘要（原文）

The growing popularity of Contrastive Language-Image Pretraining (CLIP) has led to its widespread application in various visual downstream tasks. To enhance CLIP’s effectiveness and versatility, efficient few-shot adaptation techniques have been widely adopted. Among these ap- proaches, training-free methods, particularly caching meth- ods exemplified by Tip-Adapter, have gained attention for their lightweight adaptation without the need for additional fine-tuning. In this paper, we revisit Tip-Adapter from a ker- nel perspective, showing that caching methods function as local adapters and are connected to a well-established ker- nel literature. Drawing on this insight, we offer a theoretical understanding of how these methods operate and suggest multiple avenues for enhancing the Tip-Adapter baseline. Notably, our analysis shows the importance of incorporating global information in local adapters. Therefore, we subse- quently propose a global method that learns a proximal reg- ularizer in a reproducing kernel Hilbert space (RKHS) using CLIP as a base learner. Our method, which we call Pro- KeR (Proximal Kernel ridge Regression), has a closed form solution and achieves state-of-the-art performances across 11 datasets in the standard few-shot adaptation benchmark. Code is available at https://ybendou.github.io/ProKeR/

## 关键词（原文）

—

## 我的笔记

> 详读见 → [[ProKeR 精读笔记]]

三个判断：

1. 它真正的贡献不是新算法，而是把"缓存方法"整体收进核回归框架——之后所有 Tip-Adapter 变体都能套同一个理论。
2. **Table 1（超参迁移）与 Table 2（测试集调参）结论相反**：迁移协议下 ProKeR 赢 APE 约 2 点，测试集调参协议下反输 0.4 点、被 GDA 拉开 6 点。这是"评测协议"值得单独成文的现成证据。
3. 换 backbone 的收益（ResNet-50 → ViT-B/16，+8.8 点）远大于换方法（+1 点），说明这个赛道里"公平对比"比"新模块"更值钱。

## 关联

- 技术路线：[[Optimization-based 优化基础]]、[[Metric-based 度量学习]]
- 前作：[[077 Tip-Adapter Training-free Adaption of CLIP]]
- 同批导入：[[076 Conditional Prompt Learning]]、[[078 MaPLe Multi-modal Prompt Learning]]、[[079 Learning to Prompt for Vision-Language]]
- 概念：[[原型网络 Prototypical Networks]]、[[k-近邻分类]]、[[泛化理论]]
- 导入批次：[[收件箱导入记录]]

## 溯源

- 原路径：`收件箱/ProKeR_A_Kernel_Perspective_on_Few-Shot_Adaptation_of_Large_Vision-Language_Models.pdf`
- 归档：`_attachments/收件箱/ProKeR_A_Kernel_Perspective_on_Few-Shot_Adaptation_of_Large_Vision-Language_Models.pdf`
- 全文抽取：[[正文 · 080 ProKeR A Kernel Perspective on Few-Shot]]（55125 字）