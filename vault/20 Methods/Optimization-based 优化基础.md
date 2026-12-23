---
type: method
title: "Optimization-based 优化基础"
family: "Optimization-based"
count: 25
tags: [method]
created: 2026-11-30
---

# Optimization-based 优化基础

> [!info] 路线定义
> 关注“如何用少量样本有效更新参数”：元学习初始化（MAML 系）、参数高效微调（Adapter/LoRA/Prompt）、强化微调、样本选择。

## 这条路线的共同假设

假设“好的初始化/好的更新方向”比“好的度量”更重要：少量梯度步就能到新任务的最优附近。

## 本路线论文（25 篇）

### 报告派生卡（8 篇）

- [[10 ACSESS]] — 23种选择策略自动组合
- [[12 Hebbian Memory Routing]] — MLP路由器控制赫布记忆贡献与更新
- [[14 SWIFT]] — 温度锐化+阶段性微调+开放数据检索
- [[15 Pain Assessment]] — 主体级小样本适配
- [[16 Federated Seizure]] — 两阶段联邦小样本学习
- [[19 PointRFT]] — 强化微调+精度奖励与分散奖励
- [[23 Less is More]] — AEP理论保证+降熵循环神经网络
- [[30 ALFA Task-Adaptive Hyperparameters]] — 元网络gφ依据当前梯度与权重逐元素生成α和β，只训更新规则不训初始权重

### 导入卡（17 篇）

- [[003 基于BP-DFO Faster R-CNN的工业产品小样本表面缺陷检测模型]] — 在 FPN 结构后接「平衡金字塔」模块，让不同尺度的共享特征权重均衡，缓解特征不平衡
- [[004 大模型参数高效微调方法综述技术趋势与挑战]] — 按「加性（Adapter/Prefix）、选择性、重参数化（LoRA 系）、混合」四类梳理参数高效微调
- [[023 基于元学习的小样本漏洞检测模型]] — 表示层：语法特征提取 + 语义增强的漏洞切片，用 CodeBERT 编码
- [[024 基于图的元学习的小样本虚假评论检测算法]] — 问题设定：属性图上正样本极少，多关系邻居信息难以有效聚合
- [[031 基于深度元学习的小样本图像分类研究综述]] — 从问题定义出发，把深度元学习小样本分类分为优化式、度量式、模型式三条路线
- [[052 基于匹配网络模型的小样本机器学习方法研究]] — 以 Matching Networks 为骨架，在中文场景下做复现与改进（学位论文，偏工程）
- [[062 Dual Adaptive Representation Alignment f]] — 原型特征对齐：把支持实例重校准为原型，再用可微闭式解把原型重投影到查询空间
- [[064 Revisiting Logistic-softmax Likelihood i]] — 重设 logistic-softmax 似然：加温度参数控制先验置信水平
- [[065 （中译）2310.10379v2的全文翻译]] — 重设 logistic-softmax 似然：加温度参数控制先验置信水平
- [[066 Understanding Cross-Domain Few-Shot Lear]] — 利用目标域少量无标签数据，在预训练阶段做自监督学习
- [[070 Meta R-CNN Towards General Solver for In]] — 把元学习器接到检测框架上，形成 Meta R-CNN，处理实例级少样本
- [[072 Model-Agnostic Meta-Learning for Fast Ad]] — 学一个「好的初始化」$\theta$，使新任务上少量梯度步即可适应
- [[077 Tip-Adapter Training-free Adaption of CLIP]] — 免训练：支持集特征 + one-hot 标签构成 key-value 缓存
- [[080 ProKeR A Kernel Perspective on Few-Shot]] — Tip-Adapter 的 $\exp(-\beta(1-xS^\top))$ 就是 RBF 核，其第二项等于 Nadaraya-Watso
- [[082 AgriFewNet—A Lightweight RGB Few-Shot]] — 以双空间/通道注意力的 ResNet-18 提取 RGB 特征，结合 MAML 元学习与原型分类器做少样本适配。
- [[085 Enhancing Few-Shot Learning in Lightweight]] — 以 ResNet12 为教师，对学生 Conv4 同时做基类输出 KL 蒸馏和经 Tukey 幂阶梯校准的特征 MSE 蒸馏，测试时用支持集训练逻辑回归分类器。
- [[087 Does Combining Parameter-efficient Modules]] — 冻结基础模型，将多个预训练 LoRA 增量做等权平均或学习 softmax 加权平均后用于下游少样本适配。

## 优势

- 上限高：允许模型真正改变，能适应与新任务差异较大的分布。
- 与预训练模型天然兼容：只需调很少的参数就能落地。
- 方法成熟：MAML/ProtoNet 之后有大量可复现基线。

## 局限

- 训练不稳：二阶梯度、任务采样、内循环步数都影响结果，复现成本高。
- 容易过拟合支持集：1-shot 时几步更新就可能把先验冲掉。
- 超参敏感：学习率、内循环步数、提示长度对结果影响远超论文报告的方差。

## 什么时候选 / 不选

- **选**：任务分布与预训练分布差距大、且允许一次训练时；或者只需调极小参数（PEFT）就能追上全量微调时。
- **不选**：只有 1–4 shot 且不能承担训练成本时，先试免训练的度量/缓存方法（Tip-Adapter 路线）。

## 与其他路线的关系

与 Metric 的关系：两者是“改特征”与“改参数”的两条路，ProKeR 证明在 CLIP 上二者可以互相翻译（核回归视角）。

> [!note] 证据分级
> 路线判断属〔领域经验/通用认识〕；论文一句线取自卡片 frontmatter 的 `core_method`。