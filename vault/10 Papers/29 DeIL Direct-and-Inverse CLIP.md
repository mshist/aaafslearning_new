---
type: paper
title: "DeIL: Direct-and-Inverse CLIP for Open-World Few-Shot Learning"
short: "DeIL"
authors: ["Shuai Shao", "Yu Bai", "Yan Wang", "Baodi Liu", "Yicong Zhou"]
year: 2024
venue: "CVPR 2024, pp. 28505-28514"
arxiv: ""
doi: ""
status: published
method_family: "Model-based"
application: []
tags: [paper, method/model-based, 开放世界, 噪声标签, CLIP]
cssclasses: [paper-card]
key_finding: "正逆向两段式先纠错再分类，噪声比例0.1到0.9准确率几乎不掉，11个数据集SOTA"
source_file: "科研/调研报告论文/DeIL_CVPR2024.pdf"
created: 2026-12-06
evidence_tier: primary-verified
read_status: "未读"
core_method: "CLIPN逆向判噪+CLIP正向纠错+DALL-E扩样，可训练DeIL-Adapter分类对比联合学习"
---
# DeIL: Direct-and-Inverse CLIP for Open-World Few-Shot Learning

> [!abstract] 一句话结论
> 正逆向两段式先纠错再分类，噪声比例 0.1 到 0.9 准确率几乎不掉，11 个数据集 SOTA。

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Shuai Shao / Yu Bai / Yan Wang / Baodi Liu / Yicong Zhou |
| 单位 | 之江实验室 / 中国石油大学（华东）/ 北京航空航天大学 / 澳门大学 |
| 出处 | CVPR 2024, pp. 28505–28514 |
| 技术路线 | [[Model-based 模型与上下文]] |
| 代码 | https://github.com/The-Shuai/DeIL |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/DeIL_CVPR2024.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/DeIL_CVPR2024.pdf#height=850]]

## 三句话复述

1. **动机**：真实场景里支持集标签是脏的（可能标成别的可见类，也可能来自未见类），1-shot 下一条错标签就足以毁掉原型——这就是 OFSL。
2. **方法**：把“一步分类”拆成两步：CLIPN 逆向判噪、CLIP 正向纠错；DALL-E 生成额外图像扩样；最后只训练一个 DeIL-Adapter，分类损失与对比损失联合更新。
3. **结果**：11 个数据集 SOTA；ImageNet 1-shot 下噪声比例 0.1 → 0.9，准确率 62.37 → 62.11，几乎是一条水平线。

## 方法要点

- **DeIL-Pretrainer（冻结，plug-and-play）**：逆向模板 “A photo without {CLASSNAME}” 让 CLIPN 输出“样本不属于某类”的概率，与给定标签比对、超过阈值 ε 即判噪；再用 CLIP 正向相似度纠正标签。
- **DALL-E（冻结）**：按纠正后的标签生成额外样本，补足 1-shot 数据量。
- **DeIL-Adapter（唯一可训练）**：正向出预测算分类损失；逆向用 CLIPN 挑负样本、预测标签当正样本算对比损失；两损失联合更新。
- **推理期**：只走 Adapter 分类分支，不需要 DALL-E 与判噪循环。

## 关键实验

ImageNet 1-shot，噪声比例 0.1 / 0.3 / 0.5 / 0.7 / 0.9：

| 适配器 | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
| :-- | --: | --: | --: | --: | --: |
| Linear-probe | 21.30 | 17.45 | 15.32 | 10.66 | 15.97 |
| Tip-Adapter | 60.88 | 59.51 | 60.37 | 59.29 | 57.13 |
| CLIP-Adapter | 59.60 | 56.73 | 53.44 | 49.17 | 33.64 |
| **DeIL-Adapter** | **62.37** | **62.28** | **62.42** | **62.27** | **62.11** |

- 消融：去掉 Pretrainer 至少掉 0.5 个点，判噪与纠错两步都必要。

## 概念澄清（汇报口径）

这里的“开放世界”是**支持集标签被污染（含来自未见类的噪声）**，不是“主动发现未知类”。要讲“发现未知类”应引同组 CO3（AAAI 2024，CLIP+DINO+GPT-3+DALL-E）。

## 局限

- 依赖 CLIP、CLIPN、DALL-E 三个大模型，算力与生成成本高；DALL-E 生成图的分布偏差未量化。
- 阈值 ε 人工设定，对噪声比例先验的敏感度需要复现才知道。
- 负样本质量外包给 CLIPN，CLIPN 失效时整条链会断。
- 评测集中在 1-shot；噪声 0.9 时仍稳，值得追问评测设定是否偏乐观。

## 精读路线

1. Figure 1（4-way 拆成先筛 1 类、再 3-way 决策）——全文唯一核心思想。
2. Figure 2 流程图（判噪纠错 → DALL-E 扩样 → Adapter 分类）。
3. 4.2 Eq.4 Mask 定义 + 4.3 两个损失。
4. Figure 5 + Table 3 抗噪曲线 → 5.4 Direct-and-Inverse 概念效率。

## 我的笔记

> 读完在这写：它固定了什么变量、换了什么变量；能不能借到我的课题里。

## 关联

- 技术路线：[[Model-based 模型与上下文]]
- 概念：[[视觉语言模型 VLM]] [[对比学习 Contrastive Learning]] [[样本选择]] [[分布外泛化 OOD]]
- 同路线：[[076 Conditional Prompt Learning]] [[078 MaPLe Multi-modal Prompt Learning]]

## 溯源

- 原件与数字均来自 CVPR 2024 官方开放获取版（CVF），frontmatter 标 `evidence_tier: primary-verified`。
