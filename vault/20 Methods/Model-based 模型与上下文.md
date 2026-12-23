---
type: method
title: "Model-based 模型与上下文"
family: "Model-based"
count: 20
tags: [method]
created: 2026-11-30
---

# Model-based 模型与上下文

> [!info] 路线定义
> 把小样本能力寄托在模型结构或预训练先验上：上下文学习（ICL）、提示调优、记忆增强、贝叶斯元学习。

## 这条路线的共同假设

假设大模型已经“会”，任务只是把它已有的能力引导出来；不需要新增参数，只需要好的提示/上下文/结构。

## 本路线论文（20 篇）

### 报告派生卡（10 篇）

- [[02 FewMMBench]] — 评估26个开源MLLMs的ICL与CoT提示
- [[03 FLARE]] — 反射机制+少量参考示例优化指令
- [[06 VISION]] — 免微调序列推理+双上下文融合+无监督任务生成
- [[08 Neural Force Field]] — NODE扩展的连续显式力场表示
- [[09 NeuFS]] — 神经元激活表示+双准则样本选择
- [[11 Compositional CFSL]] — 表示学习与组合推理解耦的双阶段策略
- [[24 ICL as Bayesian]] — ICL风险分解为贝叶斯差距与后验方差
- [[25 Meta-Sel]] — 监督元学习评分函数选择演示
- [[26 FairTPT]] — 最小化目标边际熵、最大化虚假边际熵
- [[29 DeIL Direct-and-Inverse CLIP]] — CLIPN逆向判噪+CLIP正向纠错+DALL-E扩样，可训练DeIL-Adapter分类对比联合学习

### 导入卡（10 篇）

- [[005 Matching Networks for One Shot Learning]] — 预测方式：用 attention kernel 对支持集做加权求和，$\hat{y}=\sum_i a(x,x_i)y_i$，不做梯度更新
- [[055 基于贝叶斯脉冲神经网络的小样本图像分类算法研究]] — 用脉冲神经网络（SNN）承载少样本图像分类，主打低能耗
- [[063 Prompt, Generate, Then Cache Cascade of]] — 级联四种预训练先验：CLIP 的语言对比、DINO 的视觉对比、DALL·E 的视觉生成、GPT-3 的语言生成
- [[067 Angular Isotonic Loss Guided Multi-Layer]] — 指出交叉熵会破坏查询与支持之间的相似度序关系，这是 FSFG 的隐性瓶颈
- [[071 Task-Adaptive Prompted Transformer for C]] — 任务自适应提示：由支持集动态生成 prompt 注入 ViT，而非固定提示
- [[075 Task-Adaptive Prompted Transformer for C]] — 不是论文，是对 MetaPrompt 的「双模式研读报告」（模板化拆解 + 批判）
- [[076 Conditional Prompt Learning]] — 诊断 CoOp：学到的静态提示在未见类上不泛化（base→new 明显掉点）
- [[078 MaPLe Multi-modal Prompt Learning]] — 视觉与语言两侧同时学习提示，并用耦合函数保持两层提示的方向一致
- [[079 Learning to Prompt for Vision-Language]] — 把 prompt 里的 context words 变成可学习的连续向量（16 或 8 个 token）
- [[083 Lightweight CNN–Transformer Hybrid Network]] — 设计 Lite-Conv 与 Lite-ViT 交替的轻量混合骨干，结合伪标签引导与对比边界增强模块训练。

## 优势

- 零训练：改提示即可，工程成本最低。
- 可解释性好：错例能直接看到是哪个示例/指令导致的。
- 在多模态大模型上通常是唯一可行路线（无法为每个任务微调）。

## 局限

- 收益不稳定：示例顺序、格式、措辞都会显著改变结果（FewMMBench 已实测）。
- 上下文长度受限：示例多了反而退化。
- 难以量化“学会了什么”：没有参数变化，能力边界说不清。

## 什么时候选 / 不选

- **选**：模型足够大、任务可用自然语言描述、无法承担训练时；或者需要快速验证任务可行性时。
- **不选**：任务需要精确的数值输出或强分布外泛化时，ICL 的收益通常不足以支撑结论。

## 与其他路线的关系

与 Optimization 的关系：提示调优（CoOp/MaPLe）其实是把“离散提示”变成“可学习参数”，是两条路的交集。

> [!note] 证据分级
> 路线判断属〔领域经验/通用认识〕；论文一句线取自卡片 frontmatter 的 `core_method`。