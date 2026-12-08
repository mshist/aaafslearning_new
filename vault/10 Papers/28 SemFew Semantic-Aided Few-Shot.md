---
type: paper
title: "Simple Semantic-Aided Few-Shot Learning"
short: "SemFew"
authors: ["Hai Zhang", "Junzhe Xu", "Shanlin Jiang", "Zhenan He"]
year: 2024
venue: "CVPR 2024"
arxiv: "2311.18649"
doi: ""
status: published
method_family: "Metric-based"
application: []
tags: [paper, method/metric-based, 语义辅助, 原型增强]
cssclasses: [paper-card]
key_finding: "语义进化自动生成高质量类别描述，两层网络即可在六个基准上超越复杂语义融合方法"
source_file: "科研/调研报告论文/2311.18649.pdf"
created: 2026-12-06
evidence_tier: primary-verified
read_status: "未读"
core_method: "WordNet定义+GPT-3.5语义进化生成描述，两层SemAlign重构类原型"
---
# Simple Semantic-Aided Few-Shot Learning（SemFew）

> [!abstract] 一句话结论
> 语义进化自动生成高质量类别描述，两层网络即可在六个基准上超越复杂语义融合方法。

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | Hai Zhang / Junzhe Xu / Shanlin Jiang / Zhenan He |
| 单位 | 四川大学计算机学院（通讯：贺喆南） |
| 出处 | CVPR 2024 · arXiv:2311.18649 |
| 技术路线 | [[Metric-based 度量学习]] |
| 代码 | https://github.com/zhangdoudou123/SemFew |
| 原件 | [[_attachments/小样本学习论文/科研/调研报告论文/2311.18649.pdf\|打开原件]] |

## 原文 PDF

> [!example]- 📄 展开原文（在 Obsidian 内直接读，不跳转、不开外部软件）
> ![[_attachments/小样本学习论文/科研/调研报告论文/2311.18649.pdf#height=850]]

## 三句话复述

1. **动机**：语义能给小样本补特征，但类名太短有偏（如 ear 在 miniImageNet 里其实是玉米），人工属性标签又太贵；以往工作把语义融合网络做得越来越复杂。
2. **方法**：先从 WordNet 取定义，再用 GPT-3.5-turbo 改写扩写（SemEvo 语义进化），得到只描述本类的高质量语义；用一个两层 MLP（SemAlign）把视觉特征与语义特征拼接后重构类原型。
3. **结果**：六个基准 SOTA，5-way 1-shot：miniImageNet 77.63、TieredImageNet 78.96、CIFAR-FS 83.65、FC100 54.36；跨域 CUB 59.07、Places 64.01。

## 方法要点

- **SemEvo（语义进化）**：类名 → WordNet 定义 → LLM 扩写，提示词为 `{Definition} is the definition of the {Name}. Please rewrite and expand this definition ... Briefness is required, using only one paragraph.`。产物只描述本类，不向新类泄漏信息。
- **SemAlign**：$h(f(x),g(s))=\sigma([f(x)\cdot g(s)]^\top W_1)W_2$，两层全连接 + LeakyReLU，隐层 4096 维。
- **训练目标**：让重构原型逼近 base 集类中心，$\min \mathbb{E}\lVert h(f(x_i),g(s_i))-c_y\rVert_1$（L1 损失）；视觉骨干先按 FEAT / FewTURE 设置预训练，再只训 h 50 个 epoch（Adam，lr 1e-4）。
- **测试期**：$r_t=\frac1K\sum h(f(x_i),g(s_t))$，再与视觉均值做凸组合 $p_t=k\,r_t+(1-k)\,u_t$，余弦距离分类。

## 关键实验

| 设置 | miniImageNet | TieredImageNet | CIFAR-FS | FC100 | CUB（跨域） | Places（跨域） |
| :-- | --: | --: | --: | --: | --: | --: |
| SemFew（ResNet-12）1-shot | 77.63 | 78.96 | 83.65 | 54.36 | 59.07 | 64.01 |
| SemFew（ResNet-12）5-shot | 83.04 | 85.88 | 87.66 | 62.79 | 72.47 | 74.70 |
| SemFew-Trans（Swin-T）1-shot | 78.94 | 82.37 | 84.34 | 54.27 | — | — |

- 消融：语义换成类名模板（SemFew-Name），CUB 59.07 → 57.58、Places 64.01 → 63.22 → **增益来自语义质量而非网络结构**。
- 对齐来源消融：纯视觉（V⇒C）最差，纯语义（S⇒C）已很强，两者拼接最好。

## 局限

- 5-shot 上不全面领先：miniImageNet 83.04 < FewTURE 86.38，**增益集中在 1-shot**。
- 语义靠 LLM 离线生成，每类一次 API 调用，存在成本与版本漂移问题，论文未报告生成失败率。
- 监督信号仍是 base 类中心，没有跳出 episode + 类中心回归的归纳偏置。
- 跨域绝对精度仍低（CUB 59.07），正好接跨域小样本方向。

## 精读路线

1. Figure 1（外围特征 → 原型特征）+ Figure 2（SemEvo 提示词与产物）。
2. 3.2 SemEvo → 3.3 Eq.3–6（对齐损失、测试重构、凸组合）。
3. Table 1 / Table 3 → 4.4.1 对齐来源消融。
4. 4.2 实现细节：只训 h、50 epoch，是最省事的可复现点。

## 我的笔记

> 读完在这写：它固定了什么变量、换了什么变量；能不能借到我的课题里。

## 关联

- 技术路线：[[Metric-based 度量学习]]
- 概念：[[原型网络 Prototypical Networks]] [[数据增强]]
- 同路线：[[01 Good Enough Embedding]]

## 溯源

- 原件与数字均来自 CVPR 2024 官方开放获取版（CVF），frontmatter 标 `evidence_tier: primary-verified`。
