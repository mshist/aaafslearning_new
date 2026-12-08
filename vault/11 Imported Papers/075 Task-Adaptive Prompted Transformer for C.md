---
type: note
title: "Task-Adaptive Prompted Transformer for Cross-Domain Few-Shot Learning 双模式研读报告"
short: "Task-Adaptive Prompted T"
authors: []
year: 
venue: "arXiv 预印本 (arXiv:1903.03096)"
arxiv: 
doi: ""
status: report
method_family: "Model-based"
application: []
tags: [paper, import]
cssclasses: [paper-card]
key_finding: "（未抽到摘要段，可能是扫描件或版式特殊，请直接看原件）"
source_file: "科研/第八周/MetaPrompt_CDFSL_研读报告.pdf"
import_batch: "小样本学习论文"
text_chars: 14538
created: 2026-11-29
note: "与 071 同题；本卡源自研读报告 PDF，arXiv:1903.03096 与该文不符，引用请回 071"
year_status: 待核
read_status: "未读"
core_method: "不是论文，是对 MetaPrompt 的「双模式研读报告」（模板化拆解 + 批判）"
---
# Task-Adaptive Prompted Transformer for Cross-Domain Few-Shot Learning 双模式研读报告

> [!abstract] 一句话结论
> （未抽到摘要段，可能是扫描件或版式特殊，请直接看原件）
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | — |
| 出处 | arXiv 预印本 · arXiv:1903.03096 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 应用领域 | — |
| 原件 | [[_attachments/小样本学习论文/科研/第八周/MetaPrompt_CDFSL_研读报告.pdf\|打开原件（研读报告 PDF）]] |
| 全文 | [[正文 · 075 Task-Adaptive Prompted Transformer for C]] |
| 原始目录 | 科研/第八周 |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/第八周/MetaPrompt_CDFSL_研读报告.pdf#height=850]]

## 方法要点

- 不是论文，是对 MetaPrompt 的「双模式研读报告」（模板化拆解 + 批判）
- 保留价值在于阅读方法样例；引用论文本身请用 [[071 Task-Adaptive Prompted Transformer for C]]

> 依据：卡片摘要〔原文〕+ 全文小节结构〔正文镜像〕；未逐段精读，细节以原件为准。

## 数学推导

> [!tip]- 📇 公式索引 · 点「详解」→ 怎么推出来 / 有什么用 / 别的论文怎么改
> 本篇共 2 个核心公式（推导中间的代数步骤不单列，来源都在下表条目里）。百科条目在 [[📐 公式词典]]；数学原理在 [[📐 数学预备]]。
>
> | # | 公式 | 在这篇里干什么 | 详解 |
> | :-- | :-- | :-- | :-- |
> | 1 | $\mathbf{P}=G_\psi(\mathrm{Agg}(\{f(x_i)\}))$ | 任务条件提示 | [[ƒ09 适配与提示#F-54 实例条件提示（CoCoOp）\|F-54]] |
> | 2 | 元学习目标 | 内外层联合优化 | [[ƒ05 Episode 与元学习#F-30 元目标（外层的期望）\|F-30]] |

> [!warning] 这不是一篇论文
> 本卡是一份 **MetaPrompt 研读报告**（模板化拆解 + 批判），不是论文本身。引用论文请用 [[071 Task-Adaptive Prompted Transformer for C]]。

### 这份报告里的推导骨架

报告把 MetaPrompt 拆成三块，数学上对应：

1. **任务表示**：$\mathbf{t}=\mathrm{Agg}(\{f(x_i)\})$ —— 支持集特征的池化，聚合算子选均值还是注意力，决定对 $K$ 的敏感度。
2. **提示生成**：$\mathbf{P}=G_\psi(\mathbf{t})$ —— 从任务表示到 $L\times d$ 的映射，本质是"以任务为条件的超网络"。
3. **注入与分类**：$\mathbf{z}_{l+1}=\mathrm{MSA}([\mathbf{P}_l;\mathbf{z}_l])$，末端线性分类。

### 报告提出的批判（可作为阅读时的检查项）

- 任务表示用简单池化，$K$ 极小时估计方差大；
- 插入位置未做消融的敏感性分析时不成立；
- 86.0% 的 Meta-Dataset 均值掩盖了单数据集方差，需看逐数据集结果。

> [!warning] 使用建议
> 这份报告的价值是"阅读方法样例"——它演示了如何把一篇方法论文拆成"表示 / 生成 / 注入 / 评价"四段。写自己的笔记时可以套这个骨架，但**不要把它当论文引用**。

## 摘要（原文）

（未抽到摘要段，可能是扫描件或版式特殊，请直接看原件）

## 关键词（原文）

—

## 我的笔记

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 应用领域：—
- 同批次：[[导入总表 2026-11-29]]

## 溯源

- 原件路径：`D:\小样本学习论文` → 已归档至 `_attachments/小样本学习论文/科研/第八周/MetaPrompt_CDFSL_研读报告.md`
- 全文抽取：[[正文 · 075 Task-Adaptive Prompted Transformer for C]]（14538 字）