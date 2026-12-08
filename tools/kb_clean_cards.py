#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
kb_clean_cards.py — 第二轮元数据清洗（2026-11-30）

解决的问题：
  1. 导入卡 key_finding 抽取噪声：前导 "." / ":" / "—" / "III Abstract" / 页眉（首页用纸…），尾部 "…" 截断
  2. application 由关键词误配（如 Tip-Adapter→软件工程），按人工映射表重标
  3. authors 占位值（CNKI / 研读报告 / KAIST DS）
  4. 「元信息」表与 frontmatter 不同步（venue=ECCV 但出处写 arXiv；年份修正后表内仍是 2026）
  5. 报告派生卡加 evidence_tier=report-unverified，空年份加 year_status=待核

用法：python tools/kb_clean_cards.py            # 执行
      python tools/kb_clean_cards.py --dry-run  # 只打印将要改动的摘要
"""
import re
import sys
from pathlib import Path

VAULT = Path(r"D:\aaafslearning_new\vault")
IMP = VAULT / "11 Imported Papers"
PAP = VAULT / "10 Papers"

# 人工映射：编号 -> 应用领域（只标与 40 Domains 页面对得上的，宁缺毋滥）
IMPORTED_DOMAIN = {
    "003": "工业视觉", "017": "人脸识别", "023": "软件工程",
    "024": "文本分类与检测", "027": "文本分类与检测", "028": "工业视觉",
    "029": "工业视觉", "032": "遥感图像", "061": "人脸识别",
}
# 领域短名 -> 实际页面名（只有与概念同名的才加「（领域）」后缀）
DOMAIN_PAGE = {
    "工业视觉": "工业视觉（领域）", "人脸识别": "人脸识别（领域）",
    "软件工程": "软件工程（领域）", "医疗健康": "医疗健康（领域）",
    "物理推理": "物理推理（领域）", "机器人操作": "机器人操作（领域）",
    "自动驾驶": "自动驾驶（领域）", "动作识别": "动作识别",
    "三维点云": "三维点云", "音频语音": "音频语音",
    "文本分类与检测": "文本分类与检测", "遥感图像": "遥感图像",
}

AUTHOR_JUNK = {'[]', '["CNKI"]', '["研读报告"]', '["KAIST DS"]'}

# 已读状态（其余默认未读）
READ_STATUS = {"080": "读完", "077": "在读", "076": "在读"}

# 英文摘要卡的中文一句话结论（据摘要首段概括，未核对实验数字）
CN_FINDING = {
    "004": "系统梳理大模型参数高效微调的三类做法（Adapter/LoRA/Prompt）并比较成本与效果",
    "005": "用注意力在支持集上做端到端可微的最近邻匹配，1-shot 也能训练",
    "023": "针对传统漏洞检测在开源代码上泛化不足，提出元学习少样本漏洞检测模型 MetaFSVD",
    "024": "针对标注极少的属性图，用图元学习聚合多关系邻居信息做虚假评论检测",
    "030": "把度量式小样本拆成类表示学习与相似度度量两条主线，梳理低维嵌入空间的做法",
    "031": "综述基于深度元学习的小样本图像分类算法，按元学习范式归类近年进展",
    "052": "以匹配网络为核心研究小样本机器学习方法（中文学位论文）",
    "053": "以度量学习为主线研究小样本学习，重点在类表示与距离度量",
    "054": "针对任务量大、过拟合严重的问题，提出深度网络的快速少样本学习算法",
    "055": "用贝叶斯脉冲神经网络缓解小样本图像分类的数据不足与不确定性",
    "056": "研究马氏距离度量学习算法及其在工业智能化场景中的应用",
    "057": "用高斯混合模型的变分自编码器做无监督表征学习，为小样本提供生成式思路",
    "058": "综述有监督距离度量学习：如何学一个能衡量样本相似性的距离度量",
    "059": "指出训练/测试同分布假设的缺陷，用概率密度比值估计改进距离度量",
    "062": "证明基础与新查询分布不一致时单步对齐不够，提出跨域的双路表示对齐",
    "063": "在 CLIP 上做“提示—生成—缓存”级联，把生成样本缓存起来做小样本识别",
    "064": "重新审视逻辑 softmax 似然，改进贝叶斯元学习在小样本分类中的不确定性建模",
    "066": "系统分析跨域小样本中源域与目标域的差距，并给出缩小差距的做法",
    "067": "指出小样本细粒度分类忽视损失函数，提出角度等距损失并做多层特征整合",
    "068": "用知识迁移解决少样本目标检测的过拟合与标注不足",
    "070": "把 Faster R-CNN 的类别分支改成元学习器，实现少样本目标检测",
    "071": "针对跨域小样本的域间差距，用任务自适应提示的 Transformer 做适配",
    "072": "学习一个对任意梯度模型适用的初始化，少量梯度步即可适配新任务",
    "073": "用类内支持样本均值作原型、按距离分类，是 1-shot 强基线",
    "074": "系统对比表明复杂元学习算法并不优于简单基线",
    "076": "用可学习的上下文向量替代手工提示，把 CLIP 适配到下游数据集",
    "077": "把支持集做成 key-value 缓存并与零样本 logits 加权融合，免训练追平微调",
    "078": "在视觉与语言两个分支同时做多模态提示学习，缓解单一文本提示的敏感",
    "079": "提出上下文优化（CoOp）：用可学习提示替代手工模板适配 CLIP",
}

# 报告派生卡（10 Papers）的原有人工领域标注，重写时保留
PAPER_DOMAIN = {
    "08": "物理推理", "15": "医疗健康", "16": "医疗健康", "17": "软件工程",
    "18": "音频语音", "19": "三维点云", "20": "动作识别", "21": "机器人操作",
    "22": "自动驾驶",
}

# 逐卡定点修正（编号 -> frontmatter 覆盖项）
CARD_OVERRIDE = {
    "049": {"arxiv": '""', "venue": '"arXiv 预印本（编号待核）"'},
    "062": {"arxiv": '""', "venue": '"arXiv 预印本（编号待核）"'},
    "075": {"note": '"与 071 同题；本卡源自研读报告 PDF，arXiv:1903.03096 与该文不符，引用请回 071"'},
}

PREFIX_JUNK = re.compile(
    r"^(?:\s*[\.\-—:：、·]+|\s*III\s*Abstract\s*[\.:]?|\s*Abstract\s*[\.:]?|"
    r"\s*首页用纸[^\n]*?题目[：:]\s*[^\n]*?研究\s*|\s*毕业论文题目[：:][^\n]*?研究\s*)+",
    re.I,
)


def split_card(text):
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", text, re.S)
    if not m:
        return None, text
    return m.group(1), text[m.end():]


def fm_get(fm, key):
    m = re.search(r"(?m)^%s[ \t]*:[ \t]*(.*)$" % key, fm)
    return m.group(1).strip() if m else ""


def fm_set(fm, key, value):
    if re.search(r"(?m)^%s[ \t]*:" % key, fm):
        return re.sub(r"(?m)^%s[ \t]*:.*$" % key, lambda _: "%s: %s" % (key, value), fm, count=1)
    return fm + "\n%s: %s" % (key, value)


def unquote(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == '"' and v[-1] == '"':
        return v[1:-1].strip()
    return v


def abstract_text(body):
    m = re.search(r"## 摘要（原文）\s*\n(.*?)(?=\n## |\Z)", body, re.S)
    return m.group(1).strip() if m else ""


def clean_text(s):
    s = re.sub(r"\s+", " ", s).strip()
    s = PREFIX_JUNK.sub("", s).strip()
    s = re.sub(r"^[\.\-—:：、\s]+", "", s)
    # 去掉参考文献编号 / 页码残留
    s = re.sub(r"^\d+\s+", "", s)
    # PDF 断行残留：英文 "natur- al" → "natural"；中文"的训练样本"中间的空格
    s = re.sub(r"([A-Za-z])-\s+([a-z])", r"\1\2", s)
    s = re.sub(r"([\u4e00-\u9fa5])[ \t]+([\u4e00-\u9fa5])", r"\1\2", s)
    return s


def first_sentences(s, limit=150):
    s = s.strip()
    if not s:
        return s
    parts = re.split(r"(?<=[。！？.!?])\s*", s)
    out = ""
    for p in parts:
        if not p.strip():
            continue
        out = (out + " " + p).strip() if out else p.strip()
        if len(out) >= 60:
            break
    if len(out) > limit:
        out = out[:limit].rstrip()
        if out and out[-1] not in "。！？.!?":
            out += "…"
    return out


def fix_key_finding(kf, body):
    raw = unquote(kf)
    cleaned = clean_text(raw)
    # 尾部截断（… / ...）或清洗后过短 → 用摘要首句重建
    if cleaned.endswith("…") or cleaned.endswith("..."):
        ab = clean_text(abstract_text(body))
        if len(ab) >= 25:
            cleaned = first_sentences(ab)
    elif len(cleaned) < 25 and not re.search(r"[\u4e00-\u9fa5]", cleaned):
        ab = clean_text(abstract_text(body))
        if len(ab) >= 25:
            cleaned = first_sentences(ab)
    elif len(cleaned) > 180:
        cleaned = first_sentences(cleaned)
    return cleaned


def venue_line(venue, arxiv, year, status):
    v = unquote(venue).strip()
    a = unquote(arxiv)
    # 出处里已带 arXiv 号的，去掉重复括号
    m = re.match(r"^arXiv\s*预印本\s*(?:\(arXiv:(.+?)\))?$", v)
    if m:
        v = "arXiv 预印本"
        if not a and m.group(1):
            a = m.group(1)
    if a == "1409.1556":  # VGG16 的编号，曾被误挂到中文译文卡
        a = ""
        v = "arXiv 预印本（编号待核）"
    parts = [v or "—"]
    if a:
        parts.append("arXiv:%s" % a)
    if year:
        parts.append(str(year))
    return " · ".join(parts)


def rewrite_meta_table(body, authors, venue_txt, domain_links):
    lines = body.split("\n")
    for i, l in enumerate(lines):
        if re.match(r"\| 作者 \|", l):
            lines[i] = "| 作者 | %s |" % (authors or "—")
        elif re.match(r"\| 出处 \|", l):
            lines[i] = "| 出处 | %s |" % venue_txt
        elif re.match(r"\| 应用领域 \|", l):
            lines[i] = "| 应用领域 | %s |" % (domain_links or "—")
    return "\n".join(lines)


def domain_links(apps):
    if not apps:
        return ""
    return "、".join("[[%s]]" % DOMAIN_PAGE.get(a, a) for a in apps)


def process(path, dry):
    text = path.read_text(encoding="utf-8")
    fm, body = split_card(text)
    if fm is None:
        return None
    changes = []

    code = path.name[:3] if path.name[:3].isdigit() else path.name[:2]

    for k, v in CARD_OVERRIDE.get(code, {}).items():
        fm = fm_set(fm, k, v)

    kf_old = fm_get(fm, "key_finding")
    kf_new = fix_key_finding(kf_old, body)
    if code in CN_FINDING and len(re.findall(r"[\u4e00-\u9fa5]", unquote(kf_old))) < 3:
        kf_new = CN_FINDING[code]
    if unquote(kf_old) != kf_new:
        fm = fm_set(fm, "key_finding", '"%s"' % kf_new.replace('"', "'"))
    # 让「一句话结论」区块与 frontmatter 保持一致
    kf_final = unquote(fm_get(fm, "key_finding"))
    m = re.search(r"\> \[!abstract\] 一句话结论\r?\n\> (.*?)\r?\n", body)
    if m and m.group(1).strip() != kf_final.strip():
        body = body[:m.start(1)] + kf_final + body[m.end(1):]

    authors = fm_get(fm, "authors")
    if authors in AUTHOR_JUNK:
        fm = fm_set(fm, "authors", "[]")
        authors = "[]"

    if path.parent == PAP:
        apps = [PAPER_DOMAIN[code]] if PAPER_DOMAIN.get(code) else []
    elif code in IMPORTED_DOMAIN:
        apps = [IMPORTED_DOMAIN[code]]
    else:
        apps = []
    fm = fm_set(fm, "application", "[]" if not apps else '["%s"]' % apps[0])

    venue = unquote(fm_get(fm, "venue"))
    arxiv = fm_get(fm, "arxiv")
    year = unquote(fm_get(fm, "year"))
    status = unquote(fm_get(fm, "status"))
    vt = venue_line(venue, arxiv, year, status)

    au_join = ""
    au_raw = fm_get(fm, "authors")
    if au_raw not in ("[]", ""):
        au_join = " / ".join(x.strip().strip('"') for x in au_raw.strip("[]").split(",") if x.strip())
    body = rewrite_meta_table(body, au_join, vt, domain_links(apps))

    if year == "" or year == "待核":
        fm = fm_set(fm, "year_status", "待核")
    else:
        fm = re.sub(r"(?m)^year_status\s*:.*\n?", "", fm).rstrip()

    if fm_get(fm, "short") in ('""', ""):
        t = unquote(fm_get(fm, "title"))
        s = re.split(r"[：:]", t)[0][:24].strip()
        fm = fm_set(fm, "short", '"%s"' % s)

    if path.parent == PAP:
        if "evidence_tier" not in fm:
            fm = fm_set(fm, "evidence_tier", "report-unverified")

    # 供 .base 视图使用的字段（原先缺失导致「阅读状态/一句话方法」全空）
    if "read_status" not in fm:
        fm = fm_set(fm, "read_status", '"%s"' % READ_STATUS.get(code, "未读"))
    if "core_method" not in fm:
        core = ""
        m = re.search(r"\*\*核心方法\*\*：(.+)", body)
        if m:
            core = m.group(1).strip()
        else:
            m2 = re.search(r"## 方法要点\s*\n(.*?)(?=\n>|\n## )", body, re.S)
            if m2:
                first = re.search(r"^- (.+)", m2.group(1), re.M)
                if first:
                    core = re.sub(r"^\*\*.*?\*\*：", "", first.group(1)).strip()
        core = re.sub(r"\s+", " ", core)[:70]
        fm = fm_set(fm, "core_method", '"%s"' % core.replace('"', "'"))

    new_text = "---\n" + fm.rstrip() + "\n---\n" + body.lstrip("\n")
    if dry:
        return (path.name, unquote(kf_old)[:50], kf_new[:50], vt)
    if new_text != text:
        path.write_text(new_text, encoding="utf-8")
        return True
    return False


def main():
    dry = "--dry-run" in sys.argv
    n = 0
    for p in sorted(IMP.glob("*.md")):
        r = process(p, dry)
        if dry and r:
            print(" • %s\n   kf: %s\n   → %s\n   出处: %s" % r)
        elif r:
            n += 1
    for p in sorted(PAP.glob("*.md")):
        if process(p, dry):
            n += 1
    print("改写 %d 张卡片" % n)


if __name__ == "__main__":
    main()
