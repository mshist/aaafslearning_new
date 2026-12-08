---
type: paper
title: "（中译）Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners的全文翻译"
short: "（中译）Prompt_Generate_Then"
authors: []
year: 
venue: "CNKI 中文文献（年份待核）"
arxiv: 
doi: ""
status: unknown
method_family: "Generation-based"
application: []
tags: [paper, import]
cssclasses: [paper-card]
key_finding: "低数据状态下的视觉识别需要深度神经网络从有限的训练样本中学习广义表示。 近年来，基于clip的方法得益于对比语言-图像预训练，显示出了良好的少镜头性能。"
source_file: "科研/第一周/Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners的全文翻译.pdf"
import_batch: "小样本学习论文"
text_chars: 33396
created: 2026-11-29
year_status: 待核
read_status: "未读"
core_method: "级联四种预训练先验：CLIP 的语言对比、DINO 的视觉对比、DALL·E 的视觉生成、GPT-3 的语言生成"
---
# （中译）Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners的全文翻译

> [!abstract] 一句话结论
> 低数据状态下的视觉识别需要深度神经网络从有限的训练样本中学习广义表示。 近年来，基于clip的方法得益于对比语言-图像预训练，显示出了良好的少镜头性能。
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | — |
| 出处 | CNKI 中文文献（年份待核） |
| 技术路线 | [[Generation-based 生成式增强]] |
| 应用领域 | — |
| 原件 | [[_attachments/小样本学习论文/科研/第一周/Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners的全文翻译.pdf\|打开原件]] |
| 全文 | [[正文 · 012 （中译）Prompt_Generate_Then_Cache_Cascade_o]] |
| 原始目录 | 科研/第一周 |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/第一周/Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners的全文翻译.pdf#height=850]]

## 方法要点

- 级联四种预训练先验：CLIP 的语言对比、DINO 的视觉对比、DALL·E 的视觉生成、GPT-3 的语言生成
- 三步流程：GPT-3 生成提示 → DALL·E 合成图像扩充支持集 → 可学习缓存自适应混合 CLIP 与 DINO 的预测
- 核心主张：低数据下的增益来自「预训练知识多样性」，而非单一模型的容量

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{p}_c^{\text{text}}=\frac1M\sum E_T(t_c)$ | 语义原型 | [[ƒ04 原型与类表示#F-25 语义原型（用文字当类的表示）\|F-25]] |
> | 2 | $z=z_0+\alpha z_{\text{cache}}$ | 缓存融合 | [[ƒ09 适配与提示#F-57 缓存模型（Tip-Adapter）\|F-57]] |

这是 [[063 Prompt, Generate, Then Cache Cascade of]] 的中译本（CaFo）。完整推导见主卡，这里只记中译的**术语对应**与一处易误读。

| 中文 | 英文 | 在推导中的位置 |
| :-- | :-- | :-- |
| 提示、生成、然后缓存 | Prompt, Generate, Then Cache | 三步流程 |
| 基础级联模型 | foundation cascade model | 级联四种预训练范式 |
| 可学习缓存 | learnable cache | 主卡式 (4) 的 $\alpha,\beta,\gamma$ |
| 语言对比 / 视觉对比 | language contrastive / visual contrastive | CLIP / DINO |
| 视觉生成 / 语言生成 | visual generation / language generation | DALL·E / GPT-3 |

### 易误读处

中译"可学习的缓存模型来自适应混合 CLIP 与 DINO 的预测"——"缓存"在这里不是 KV cache，而是**支持集键值对的存储**（key = 图像特征，value = one-hot 标签）。与 Tip-Adapter 的 cache 是同一个概念。

> [!warning] 本卡不重复推导
> 三步流程的式子、融合形式与方差分析都在 [[063 Prompt, Generate, Then Cache Cascade of]]。两卡若不一致，以英文原版 arXiv 2303.08129 为准。

## 摘要（原文）

低数据状态下的视觉识别需要深度神经网络从有限 的训练样本中学习广义表示。近年来，基于clip的方法 得益于对比语言-图像预训练，显示出了良好的少镜头 性能。然后，我们提出疑问，是否可以将更多样化的预 训练知识级联以进一步帮助少镜头表示学习。在本文 中，我们提出了CaFo，这是一种基础级联模型，它结合 了各种预训练范式的不同先验知识，以实现更好的 少量学习。我们的CaFo结合了CLIP的语言对比知识、 DINO的视觉对比知识、DALL-E的视觉生成知识和 GPT-3的语言生成知识。具体来说，CaFo的工作方式 是“提示，生成，然后缓存”。首先，我们利用GPT-3生成 文本输入，以提示具有丰富下游语言语义的CLIP。然 后，我们通过DALL-E生成合成图像，在不需要任何人 力的情况下扩展少量的训练数据。最后，我们引入了 一个可学习的缓存模型来自适应混合CLIP和DINO 的预测结果。通过这种协作，CaFo可以充分释放不同 预训练方法的潜力，并将它们统一起来，进行最先进 的少镜头分类。代码可从https://github.com/ZrrSkywalk er/CaFo获得。 1. 简介 卷积神经网络[44]和变压器[68]在具有丰富数据 集[15]的广泛视觉任务上取得了巨大成功。相反， 对于一些数据不足和资源有限的场景，few-shot学习 [63,70]也成为研究热点，其中net- * Equal contribution. †Corresponding author 图1。CaFo的级联范式。我们自适应地整合了来自四种预训练方法的 知识，并实现了强大的少射学习者。 作品被限制从有限的带有注释的图像中学习。在这 一领域已经提出了许多先前的工作，通过元学习[20, 71]、度量学习[74]和数据增强[31,73]来增强模型的 泛化能力。近年来，大规模语言图像对预训练的 CLIP[57]在开放词汇视觉识别中表现出良好的零迁 移能力。后续的CoOp[83]、CLIP-Adapter[24]和Tip- Adapter[76]进一步对其进行了扩展，实现了少射分 类，并在各种下游数据集上取得了优异的性能。这 表明，即使少拍训练数据不足，大规模预训练也赋 予了网络较强的表示能力，这对下游域的少拍学习 非常有利。既然除了CLIP之外，还存在着各种各样 的自我监督范式，我们是否可以自适应地整合他们 的预习知识，并使他们更好地协作 limited to: Yanshan University. Downloaded on August 18,2026 at 00:36:54 UTC from IEEE Xplore. Restrictions apply. Authorized licensed use 15211 979-8-3503-0129-8/23/$31. 00 ©202

## 关键词（原文）

—

## 我的笔记

## 关联

- 技术路线：[[Generation-based 生成式增强]]
- 应用领域：—
- 同批次：[[导入总表 2026-11-29]]

## 溯源

- 原件路径：`D:\小样本学习论文` → 已归档至 `_attachments/小样本学习论文/科研/第一周/Prompt_Generate_Then_Cache_Cascade_of_Foundation_Models_Makes_Strong_Few-Shot_Learners的全文翻译.pdf`
- 全文抽取：[[正文 · 012 （中译）Prompt_Generate_Then_Cache_Cascade_o]]（33396 字）