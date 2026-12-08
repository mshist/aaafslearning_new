---
type: paper
title: "Prompt, Generate, Then Cache: Cascade of Foundation Models Makes Strong Few-Shot Learners"
short: "Prompt, Generate, Then C"
authors: []
year: 2023
venue: "arXiv 预印本 (arXiv:2303.08129)"
arxiv: "2303.08129"
doi: ""
status: preprint
method_family: "Model-based"
application: []
tags: [paper, import]
cssclasses: [paper-card]
key_finding: "在 CLIP 上做“提示—生成—缓存”级联，把生成样本缓存起来做小样本识别"
source_file: "科研/第三周/Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners.pdf"
import_batch: "小样本学习论文"
text_chars: 53758
created: 2026-11-29
read_status: "未读"
core_method: "级联四种预训练先验：CLIP 的语言对比、DINO 的视觉对比、DALL·E 的视觉生成、GPT-3 的语言生成"
---
# Prompt, Generate, Then Cache: Cascade of Foundation Models Makes Strong Few-Shot Learners

> [!abstract] 一句话结论
> 在 CLIP 上做“提示—生成—缓存”级联，把生成样本缓存起来做小样本识别
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | — |
| 出处 | arXiv 预印本 · arXiv:2303.08129 · 2023 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | — |
| 原件 | [[_attachments/小样本学习论文/科研/第三周/Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners.pdf\|打开原件]] |
| 全文 | [[正文 · 063 Prompt, Generate, Then Cache Cascade of]] |
| 原始目录 | 科研/第三周 |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/第三周/Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners.pdf#height=850]]

## 方法要点

- 级联四种预训练先验：CLIP 的语言对比、DINO 的视觉对比、DALL·E 的视觉生成、GPT-3 的语言生成
- 三步流程：GPT-3 生成提示 → DALL·E 合成图像扩充支持集 → 可学习缓存自适应混合 CLIP 与 DINO 的预测
- 核心主张：低数据下的增益来自「预训练知识多样性」，而非单一模型的容量

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 4 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{p}_c^{\text{text}}=\frac1M\sum E_T(t_c)$ | 语义原型 | [[ƒ04 原型与类表示#F-25 语义原型（用文字当类的表示）\|F-25]] |
> | 2 | $\mathbf{z}_t=\sqrt{\bar\alpha_t}\mathbf{z}_0+\sqrt{1-\bar\alpha_t}\epsilon$ | 扩散生成图像 | [[ƒ08 生成与流#F-49 扩散的前向加噪\|F-49]] |
> | 3 | $z=z_0+\alpha z_{\text{cache}}$ | 缓存融合 | [[ƒ09 适配与提示#F-57 缓存模型（Tip-Adapter）\|F-57]] |
> | 4 | $\mathrm{Var}(\frac{e_1+e_2}{2})=\frac{\sigma^2(1+\rho)}{2}$ | 多样性为何有用 | [[ƒ08 生成与流#F-52 为什么"增强能降方差"（合成样本的数学依据）\|F-52]] |

### 1. 设定

少样本视觉识别，$K$ 极小。CaFo 的思路：把四种预训练先验**级联**，而不是靠单一模型容量。

### 2. 第一步：语言提示生成（GPT-3 → CLIP）

用 GPT-3 为由类名生成多样化描述 $t_c^{(1)},\dots,t_c^{(M)}$，经 CLIP 文本编码器得文本原型：

$$
\mathbf{p}_c^{\text{text}}=\frac{1}{M}\sum_{m=1}^{M}E_T\big(t_c^{(m)}\big)
$$

这一步扩的是**语义覆盖**：$M$ 个描述把类名的语义邻域铺开。

### 3. 第二步：图像合成（DALL·E → 扩充支持集）

由提示生成合成图像 $x_c^{(1)},\dots,x_c^{(S)}$，与真实支持样本一起构成扩充集：

$$
\mathcal{S}_c^{+}=\mathcal{S}_c\cup\{x_c^{(s)}\}_{s=1}^{S}
$$

图像原型：$\mathbf{p}_c^{\text{img}}=\frac{1}{|\mathcal{S}_c^+|}\sum_{x\in\mathcal{S}_c^+}E_V(x)$。

### 4. 第三步：可学习缓存混合

CLIP 与 DINO 的预测按缓存权重融合：

$$
z=\underbrace{x\,W_{\text{clip}}^\top}_{\text{CLIP 文本对齐}}+\alpha\underbrace{\exp\big(-\beta(1-xS^{+}{}^\top)\big)L}_{\text{支持集缓存}}+\gamma\underbrace{x\,W_{\text{dino}}^\top}_{\text{DINO 视觉}}
$$

$\alpha,\beta,\gamma$ 可学。DINO 项提供"纯视觉相似性"，与 CLIP 的"语言对齐相似性"互补——这是"知识多样性"的落地形式。

### 5. 为什么多样性有用

设两个预测器的误差为 $e_1,e_2$，融合后的误差方差为

$$
\mathrm{Var}\Big(\tfrac{e_1+e_2}{2}\Big)=\tfrac{1}{4}\big(\sigma_1^2+\sigma_2^2+2\rho\sigma_1\sigma_2\big)
$$

$\rho<1$ 时小于单模型方差。CLIP 与 DINO 的预训练目标不同（图文对比 vs 自监督对比），误差相关性低，因此融合收益大。

> [!warning] 推导的边界
> ① 合成图像与真实图像存在域差，直接混入会引入分布偏置；② 级联四个模型，推理成本与显存开销是单模型的数倍；③ 缓存项在 $K$ 小时噪声大，$\alpha$ 需随 $K$ 调。
>
> 证据："提示 → 生成 → 缓存三步、级联四种先验"取自摘要与要点〔原文〕；融合式与方差分解为按描述重建〔推断〕。

## 摘要（原文）

Visual recognition in low-data regimes requires deep neural networks to learn generalized representations from limited training samples. Recently, CLIP-based methods have shown promising few-shot performance beneﬁted from the contrastive language-image pre-training. We then question, if the more diverse pre-training knowledge can be cascaded to further assist few-shot representation learning. In this paper, we propose CaFo, a Cascade of Foundation models that incorporates diverse prior knowledge of various pre- training paradigms for better few-shot learning. Our CaFo incorporates CLIP’s language-contrastive knowledge, DINO’s vision-contrastive knowledge, DALL-E’s vision- generative knowledge, and GPT-3’s language-generative knowledge. Speciﬁcally, CaFo works by ‘Prompt, Generate, then Cache’. Firstly, we leverage GPT-3 to produce textual inputs for prompting CLIP with rich downstream linguistic semantics. Then, we generate synthetic images via DALL-E to expand the few-shot training data without any manpower. At last, we introduce a learnable cache model to adaptively blend the predictions from CLIP and DINO. By such col- laboration, CaFo can fully unleash the potential of different pre-training methods and unify them to perform state-of- the-art for few-shot classiﬁcation. Code is available at https://github.com/ZrrSkywalker/CaFo.

## 关键词（原文）

—

## 我的笔记

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 应用领域：[[软件工程（领域）]]
- 同批次：[[导入总表 2026-11-29]]

## 溯源

- 原件路径：`D:\小样本学习论文` → 已归档至 `_attachments/小样本学习论文/科研/第三周/Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners.pdf`
- 全文抽取：[[正文 · 063 Prompt, Generate, Then Cache Cascade of]]（53758 字）