# -*- coding: utf-8 -*-
"""build_route_pages.py — 按 method_family 重建 20 Methods 的 4 条路线页（2026-11-30）"""
import re
from pathlib import Path

V = Path(r"D:\aaafslearning_new\vault")
PAP, IMP, OUT = V / "10 Papers", V / "11 Imported Papers", V / "20 Methods"

TEXT = {
"Metric-based": dict(
  name="Metric-based 度量学习",
  define="学习一个度量空间，让同类样本靠近、异类远离，分类时用最近邻/原型做非参数决策。代表：原型网络、匹配网络、关系网络。",
  assume="假设“好的特征空间”本身就是分类器：只要嵌入足够 discriminative，少量支持样本就够用，不需要再更新参数。",
  pros=["推理便宜：一次前向 + 距离计算，无梯度更新，适合在线/边缘部署。",
        "天然支持类别增减：加一个新类只需加入支持集，不必重训。",
        "可解释：预测能追溯到具体的支持样本。"],
  cons=["性能上限被冻结特征锁死：骨干不好，度量再好也救不回来。",
        "对支持集质量敏感：一个错标样本会直接拉偏原型（无平滑机制）。",
        "局部估计有边界偏差：支持集覆盖不到的区域只能靠先验，ProKeR 正是打这个点。"],
  when="算力受限、类别频繁变化、需要可解释的最近邻决策时优先；骨干已经很强（CLIP/DINOv2）时尤其划算。",
  notwhen="支持集噪声大、类内方差大（细粒度、姿态变化）而骨干无法表达时，先解决表征再谈度量。",
  rel="与 Optimization 的关系：度量学习把“适配”放在特征空间，优化类把适配放在参数上；与 Model 的关系：提示调优本质上是在造一个更好的度量空间。",
),
"Optimization-based": dict(
  name="Optimization-based 优化基础",
  define="关注“如何用少量样本有效更新参数”：元学习初始化（MAML 系）、参数高效微调（Adapter/LoRA/Prompt）、强化微调、样本选择。",
  assume="假设“好的初始化/好的更新方向”比“好的度量”更重要：少量梯度步就能到新任务的最优附近。",
  pros=["上限高：允许模型真正改变，能适应与新任务差异较大的分布。",
        "与预训练模型天然兼容：只需调很少的参数就能落地。",
        "方法成熟：MAML/ProtoNet 之后有大量可复现基线。"],
  cons=["训练不稳：二阶梯度、任务采样、内循环步数都影响结果，复现成本高。",
        "容易过拟合支持集：1-shot 时几步更新就可能把先验冲掉。",
        "超参敏感：学习率、内循环步数、提示长度对结果影响远超论文报告的方差。"],
  when="任务分布与预训练分布差距大、且允许一次训练时；或者只需调极小参数（PEFT）就能追上全量微调时。",
  notwhen="只有 1–4 shot 且不能承担训练成本时，先试免训练的度量/缓存方法（Tip-Adapter 路线）。",
  rel="与 Metric 的关系：两者是“改特征”与“改参数”的两条路，ProKeR 证明在 CLIP 上二者可以互相翻译（核回归视角）。",
),
"Model-based": dict(
  name="Model-based 模型与上下文",
  define="把小样本能力寄托在模型结构或预训练先验上：上下文学习（ICL）、提示调优、记忆增强、贝叶斯元学习。",
  assume="假设大模型已经“会”，任务只是把它已有的能力引导出来；不需要新增参数，只需要好的提示/上下文/结构。",
  pros=["零训练：改提示即可，工程成本最低。",
        "可解释性好：错例能直接看到是哪个示例/指令导致的。",
        "在多模态大模型上通常是唯一可行路线（无法为每个任务微调）。"],
  cons=["收益不稳定：示例顺序、格式、措辞都会显著改变结果（FewMMBench 已实测）。",
        "上下文长度受限：示例多了反而退化。",
        "难以量化“学会了什么”：没有参数变化，能力边界说不清。"],
  when="模型足够大、任务可用自然语言描述、无法承担训练时；或者需要快速验证任务可行性时。",
  notwhen="任务需要精确的数值输出或强分布外泛化时，ICL 的收益通常不足以支撑结论。",
  rel="与 Optimization 的关系：提示调优（CoOp/MaPLe）其实是把“离散提示”变成“可学习参数”，是两条路的交集。",
),
"Generation-based": dict(
  name="Generation-based 生成式增强",
  define="用生成模型造出额外的支持样本或语义描述，缓解支持集规模不足；同时引入新的安全风险（后门、幻觉）。",
  assume="假设“数据不够”可以用“生成来补”：只要生成的样本落在真实分布内，就等于免费扩了支持集。",
  pros=["直接缓解样本量问题：支持集从 1 shot 变相扩到几十张。",
        "可与任何下游方法叠加：生成完再喂给 Metric 或 Optimization 都行。",
        "对长尾类别尤其有效：稀少类可以定向生成。"],
  cons=["分布偏移风险：生成样本与真实样本的域差会被下游模型放大。",
        "评估困难：提升可能来自“更像测试集”而不是“学到了知识”。",
        "安全边界：生成式增强是后门攻击的天然入口（Clean-Label Backdoor 已验证）。"],
  when="支持集极少（1–5 shot）、且你有可信的生成模型与域内验证手段时。",
  notwhen="无法验证生成样本的分布一致性时，宁可不用——错误的增强比不增强更危险。",
  rel="与 Model 的关系：多模态大模型既能做 ICL 也能做生成增强，边界正在消失。",
),
}


def fm(t):
    m = re.match(r"^---\r?\n(.*?)\r?\n---", t, re.S)
    d = {}
    if m:
        for line in m.group(1).splitlines():
            mm = re.match(r"^([A-Za-z_][\w-]*)[ \t]*:[ \t]*(.*)$", line)
            if mm:
                d[mm.group(1)] = mm.group(2).strip().strip('"')
    return d


def rows(folder):
    out = []
    for p in sorted(folder.glob("*.md")):
        f = fm(p.read_text(encoding="utf-8"))
        out.append((f.get("method_family", ""), p.stem, f.get("core_method", ""), f.get("year", "")))
    return out


allrows = rows(PAP) + rows(IMP)
for fam, tx in TEXT.items():
    mine = [r for r in allrows if r[0] == fam]
    rep = [r for r in mine if r in rows(PAP)]
    imp = [r for r in mine if r not in rep]
    lines = ["---", "type: method", 'title: "%s"' % tx["name"], 'family: "%s"' % fam,
             "count: %d" % len(mine), "tags: [method]", "created: 2026-11-30", "---", "",
             "# %s" % tx["name"], "",
             "> [!info] 路线定义", "> %s" % tx["define"], "",
             "## 这条路线的共同假设", "", tx["assume"], "",
             "## 本路线论文（%d 篇）" % len(mine), "",
             "### 报告派生卡（%d 篇）" % len(rep), ""]
    for _, n, m, y in rep:
        lines.append("- [[%s]] — %s" % (n, m))
    lines += ["", "### 导入卡（%d 篇）" % len(imp), ""]
    for _, n, m, y in imp:
        lines.append("- [[%s]] — %s" % (n, m))
    lines += ["", "## 优势", ""] + ["- %s" % p for p in tx["pros"]]
    lines += ["", "## 局限", ""] + ["- %s" % c for c in tx["cons"]]
    lines += ["", "## 什么时候选 / 不选", "",
              "- **选**：%s" % tx["when"], "- **不选**：%s" % tx["notwhen"]]
    lines += ["", "## 与其他路线的关系", "", tx["rel"], "",
              "> [!note] 证据分级", "> 路线判断属〔领域经验/通用认识〕；论文一句线取自卡片 frontmatter 的 `core_method`。"]
    (OUT / ("%s.md" % tx["name"])).write_text("\n".join(lines), encoding="utf-8")
print("重建 %d 条路线页" % len(TEXT))
