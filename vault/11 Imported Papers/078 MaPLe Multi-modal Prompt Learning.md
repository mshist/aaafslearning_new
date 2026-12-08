---
type: paper
title: "MaPLe: Multi-modal Prompt Learning"
short: "MaPLe"
authors: ["Muhammad Uzair Khattak"]
year: 2023
venue: "CVPR 2023"
arxiv: "2210.03117"
doi: ""
status: published
method_family: "Model-based"
application: []
tags: [paper, import, inbox]
cssclasses: [paper-card]
key_finding: "在视觉与语言两个分支同时做多模态提示学习，缓解单一文本提示的敏感"
source_file: "收件箱/2210.03117v3.pdf"
import_batch: "2026-11-29 17:59"
text_chars: 56397
created: 2026-11-29
read_status: "未读"
core_method: "视觉与语言两侧同时学习提示，并用耦合函数保持两层提示的方向一致"
---
# MaPLe: Multi-modal Prompt Learning

> [!abstract] 一句话结论
> 在视觉与语言两个分支同时做多模态提示学习，缓解单一文本提示的敏感
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Muhammad Uzair Khattak |
| 出处 | CVPR 2023 · arXiv:2210.03117 · 2023 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | — |
| 原件 | [[_attachments/收件箱/2210.03117v3.pdf\|打开原件]] |
| 全文 | [[正文 · 078 MaPLe Multi-modal Prompt Learning]] |
| 来源 | 收件箱/2210.03117v3.pdf |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/收件箱/2210.03117v3.pdf#height=850]]

## 方法要点

- 视觉与语言两侧同时学习提示，并用耦合函数保持两层提示的方向一致
- 多阶段渐进训练：先语言侧、再联合，避免一侧先塌缩
- 解决「只改文本提示、视觉侧无约束」导致的模态错配

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 3 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{P}^V_i=\mathbf{W}_i\mathbf{P}^T_i+\mathbf{b}_i$ | 跨模态提示耦合 | [[ƒ09 适配与提示#F-55 跨模态提示耦合（MaPLe）\|F-55]] |
> | 2 | $\mathbf{P}^T$ 可学上下文 | 文本端提示 | [[ƒ09 适配与提示#F-53 提示向量与文本分类器（CoOp）\|F-53]] |
> | 3 | $\min\mathcal{L}_{\text{stage1}}$ 再 $\min\mathcal{L}_{\text{stage2}}$ | 分阶段训练 | [[ƒ03 损失函数#F-21 多任务加权总损失\|F-21]] |

### 1. 问题

只改文本侧提示（CoOp/CoCoOp），视觉侧完全冻结 → 两侧表示不匹配。MaPLe 两侧都学，但要保证一致。

### 2. 双侧提示

文本侧第 $j$ 层：$\mathbf{P}^T_j\in\mathbb{R}^{L_T\times d}$；视觉侧第 $i$ 层：$\mathbf{P}^V_i\in\mathbb{R}^{L_V\times d}$。

### 3. 耦合函数

用线性映射从文本提示生成视觉提示：

$$
\mathbf{P}^V_i=\mathcal{F}_i\big(\mathbf{P}^T_j\big)=\mathbf{W}_i\,\mathbf{P}^T_j+\mathbf{b}_i
$$

（层对应关系 $i\leftrightarrow j$ 由网络深度决定。）这样视觉提示不独立学习，而是**被文本提示驱动**，方向自然一致。

### 4. 多阶段训练

阶段 1：只训 $\mathbf{P}^T$（视觉冻结），先让语言侧收敛；
阶段 2：联合训 $\mathbf{P}^T$ 与 $\{\mathbf{W}_i,\mathbf{b}_i\}$。

写成目标：

$$
\min_{\mathbf{P}^T}\mathcal{L}_{\text{stage1}},\qquad
\min_{\mathbf{P}^T,\mathbf{W},\mathbf{b}}\mathcal{L}_{\text{stage2}}
$$

阶段 2 从阶段 1 的最优解出发，避免"两侧同时随机初始化"时的互相拉扯。

### 5. 为什么不能一开始就联合训

若两侧都随机初始化，视觉提示会在文本提示还很差时被拉向错误方向；一旦塌缩，后续难以恢复。分阶段等价于先固定一侧给另一侧提供稳定的条件分布。

> [!warning] 推导的边界
> ① 耦合函数是线性的，表达力有限；② 阶段划分使训练成本翻倍；③ 上述耦合式与阶段划分为按"耦合函数保持方向一致 + 多阶段渐进"描述重建〔推断〕，具体层对应与是否用 MLP 须回原件核对。
>
> 证据："视觉与语言两侧同时学提示、耦合函数、多阶段渐进"取自要点〔原文〕。

## 摘要（原文）

Pre-trained vision-language (V-L) models such as CLIP have shown excellent generalization ability to downstream tasks. However, they are sensitive to the choice of input text prompts and require careful selection of prompt templates to perform well. Inspired by the Natural Language Processing (NLP) literature, recent CLIP adaptation approaches learn prompts as the textual inputs to ﬁne-tune CLIP for down- stream tasks. We note that using prompting to adapt repre- sentations in a single branch of CLIP (language or vision) is sub-optimal since it does not allow the ﬂexibility to dynam- ically adjust both representation spaces on a downstream task. In this work, we propose Multi-modal Prompt Learn- ing (MaPLe) for both vision and language branches to im- prove alignment between the vision and language represen- tations. Our design promotes strong coupling between the vision-language prompts to ensure mutual synergy and dis- courages learning independent uni-modal solutions. Fur- ther, we learn separate prompts across different early stages to progressively model the stage-wise feature relationships to allow rich context learning. We evaluate the effectiveness of our approach on three representative tasks of generaliza- tion to novel classes, new target datasets and unseen do- main shifts. Compared with the state-of-the-art method Co- CoOp, MaPLe exhibits favorable performance and achieves an absolute gain of 3.45% on novel classes and 2.72% on overall harmonic-mean, averaged over 11 diverse image recognition datasets. Our code and pre-trained models are available at https://github.com/muzairkhattak/multimodal- prompt-learning.

## 关键词（原文）

—

## 我的笔记

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 应用领域：[[软件工程（领域）]]
- 导入批次：[[收件箱导入记录]]

## 溯源

- 原路径：`收件箱/2210.03117v3.pdf`
- 归档：`_attachments/收件箱/2210.03117v3.pdf`
- 全文抽取：[[正文 · 078 MaPLe Multi-modal Prompt Learning]]（56397 字）