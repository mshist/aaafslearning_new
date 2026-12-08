---
type: paper
title: "Task-Adaptive Prompted Transformer for Cross-Domain Few-Shot Learning"
short: "Task-Adaptive Prompted T"
authors: ["Jiamin Wu", "Xin Liu", "Xiaotian Yin", "Tianzhu Zhang", "Yongdong Zhang"]
year: 2024
venue: "AAAI 2024"
arxiv: 
doi: ""
status: published
method_family: "Model-based"
application: []
tags: [paper, import]
cssclasses: [paper-card]
key_finding: "针对跨域小样本的域间差距，用任务自适应提示的 Transformer 做适配"
source_file: "科研/第八周/09068-AAAI24.WuJ.pdf"
import_batch: "小样本学习论文"
text_chars: 47697
created: 2026-11-29
read_status: "未读"
core_method: "任务自适应提示：由支持集动态生成 prompt 注入 ViT，而非固定提示"
---
# Task-Adaptive Prompted Transformer for Cross-Domain Few-Shot Learning

> [!abstract] 一句话结论
> 针对跨域小样本的域间差距，用任务自适应提示的 Transformer 做适配
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Jiamin Wu / Xin Liu / Xiaotian Yin / Tianzhu Zhang / Yongdong Zhang |
| 出处 | AAAI 2024 · 2024 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | — |
| 原件 | [[_attachments/小样本学习论文/科研/第八周/09068-AAAI24.WuJ.pdf\|打开原件]] |
| 全文 | [[正文 · 071 Task-Adaptive Prompted Transformer for C]] |
| 原始目录 | 科研/第八周 |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/第八周/09068-AAAI24.WuJ.pdf#height=850]]

## 方法要点

- 任务自适应提示：由支持集动态生成 prompt 注入 ViT，而非固定提示
- 提示学习与元学习联合：提示负责跨域对齐，元学习负责任务级快速适应
- 在 CD-FSL 基准（Meta-Dataset 系）上验证大域间隔下的增益

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 3 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{P}=G_\psi(\mathrm{Agg}(\{f(x_i)\}))$ | 由任务生成提示 | [[ƒ09 适配与提示#F-54 实例条件提示（CoCoOp）\|F-54]] |
> | 2 | $[\mathbf{z}_l']=[\mathbf{P}_l;\mathbf{z}_l]$ | 提示注入 ViT | [[ƒ09 适配与提示#F-59 注意力（缩放点积）\|F-59]] |
> | 3 | $\min_{\psi,\phi}\mathbb{E}_{\mathcal{T}}[-\sum\log p]$ | 元学习目标 | [[ƒ05 Episode 与元学习#F-30 元目标（外层的期望）\|F-30]] |

### 1. 设定

跨域少样本（CD-FSL）：源域与新域差距大，固定提示（CoOp 类）学到的上下文绑定在源域，换域即失效。MetaPrompt 让提示**由支持集现场生成**。

### 2. 提示生成

输入支持集 $\mathcal{S}=\{(x_i,y_i)\}$，先用编码器得特征，聚合为任务表示：

$$
\mathbf{t}=\mathrm{Agg}\big(\{f(x_i)\}_{i\in\mathcal{S}}\big)
$$

由轻量生成器 $G_\psi$ 产生 $L$ 个提示 token：

$$
\mathbf{P}=G_\psi(\mathbf{t})\in\mathbb{R}^{L\times d}
$$

### 3. 注入 ViT

在第 $l$ 层把提示拼到 token 序列前：

$$
[\mathbf{z}_l']=\big[\mathbf{P}_l;\ \mathbf{z}_l\big],\qquad
\mathbf{z}_{l+1}=\mathrm{MSA}\big(\mathrm{LN}([\mathbf{P}_l;\mathbf{z}_l])\big)
$$

注意力机制使图像 token 可以"读取"提示，等价于给每层注入任务条件。

### 4. 元学习目标

提示生成器与分类头一起，在外层跨任务优化：

$$
\min_{\psi,\phi}\;\mathbb{E}_{\mathcal{T}}\Big[-\sum_{q\in\mathcal{Q}_{\mathcal{T}}}\log p\big(y_q\mid q;\mathbf{P}(\mathcal{S}_{\mathcal{T}})\big)\Big]
$$

**没有内层梯度步**——"适应"通过生成提示完成，这是一次前向而非几次反传，比 MAML 快得多。

### 5. 为什么能跨大域间隔

固定提示 $\mathbf{P}$ 是常数，任务条件信息为 0；生成提示 $\mathbf{P}(\mathcal{S})$ 携带了目标域的统计信息（光照、纹理、类别外观），相当于把域信息编码进提示。域差越大，这个条件项的价值越大。

> [!warning] 推导的边界
> ① 提示由支持集生成，$K=1$ 时任务表示几乎无信息，退化为近似固定提示；② 插入层位置敏感，浅层注入影响大但训练不稳；③ 依赖强 ViT 骨干，卷积骨干上增益有限。
>
> 证据："任务自适应提示由支持集动态生成、与元学习联合、Meta-Dataset 86.0%"取自摘要与要点〔原文〕；注意力注入形式为通用做法〔通用形式〕。

## 摘要（原文）

Cross-Domain Few-Shot Learning (CD-FSL) aims at recog- nizing samples in novel classes from unseen domains that are vastly different from training classes, with few labeled samples. However, the large domain gap between training and novel classes makes previous FSL methods perform poorly. To address this issue, we propose MetaPrompt, a Task-adaptive Prompted Transformer model for CD-FSL, by jointly exploiting prompt learning and the parameter gener- ation framework. The proposed MetaPrompt enjoys several merits. First, a task-conditioned prompt generator is estab- lished upon attention mechanisms. It can ﬂexibly produce a task-adaptive prompt with arbitrary length for unseen tasks, by selectively gathering task characteristics from the con- textualized support embeddings. Second, the task-adaptive prompt is attached to Vision Transformer to facilitate fast task adaptation, steering the task-agnostic representation to incorporate task knowledge. To our best knowledge, this is the ﬁrst work to exploit a prompt-based parameter genera- tion mechanism for CD-FSL. Extensive experimental results on the Meta-Dataset benchmark demonstrate that our method achieves superior results against state-of-the-art methods. Introduction Few-Shot Learning (FSL) (Finn, Abbeel, and Levine 2017; Lee et al. 2019; Lifchitz et al. 2019; Wu et al. 2022) aims at building a model that can generalize to unseen novel classes based on only a few labeled examples. The stan- dard few-shot learning paradigm is composed of (i) a meta- training stage where a model is learned from a large train- ing set, and (ii) a meta-test stage where the learned model is adapted to novel classes from a tiny support set. In ear- lier FSL works (Zhang et al. 2020; Tian et al. 2020), the meta-train and meta-test examples share the same data dis- tribution (i.e., sampling from the same dataset like miniIm- ageNet (Vinyals et al. 2016)). Thus the learned model fails to generalize to a more practical setting, where the met

## 关键词（原文）

—

## 我的笔记

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 应用领域：[[软件工程（领域）]]
- 同批次：[[导入总表 2026-11-29]]

## 溯源

- 原件路径：`D:\小样本学习论文` → 已归档至 `_attachments/小样本学习论文/科研/第八周/09068-AAAI24.WuJ.pdf`
- 全文抽取：[[正文 · 071 Task-Adaptive Prompted Transformer for C]]（47697 字）