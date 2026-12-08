#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
ingest_batch.py — 把外部论文文件夹批量灌进本地知识库

用法:
  python tools/ingest_batch.py report   # 清点 + 去重, 输出 kb_data/ingest_report.json
  python tools/ingest_batch.py extract  # 抽文本, 输出 kb_data/ingest_text/<key>.txt
  python tools/ingest_batch.py cards    # 生成卡片 md (10 Papers / 90 Sources) + 复制附件
"""
import argparse
import hashlib
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VAULT = ROOT / "vault"
DATA = ROOT / "kb_data"
REPORT = DATA / "ingest_report.json"
TEXTDIR = DATA / "ingest_text"
SRC = Path("D:/小样本学习论文")

DOC_EXT = {".pdf", ".caj", ".docx", ".doc", ".pptx", ".md", ".txt", ".epub", ".xlsx", ".xls", ".ipynb"}
PAPER_EXT = {".pdf", ".caj", ".docx", ".doc"}
JUNK_EXT = {".exe", ".msi", ".dll", ".ocx", ".ini", ".es6", ".zip", ".png", ".lnk"}
CN_NUM = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "十": 10}


def norm_name(p: Path) -> str:
    """去掉 (1)/(备份)/的全文翻译 之类的噪音, 用于识别同一篇文献的不同副本"""
    s = p.stem
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"[（(]\s*(备份|副本|\d+)\s*[)）]", "", s)
    s = re.sub(r"的全文翻译|全文翻译|译文_?|\[arXiv\]", "", s)
    s = re.sub(r"[\s_\-—]+", "", s).lower()
    return s


def md5(p: Path) -> str:
    h = hashlib.md5()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def week_no(rel: Path) -> str:
    for part in rel.parts:
        m = re.search(r"第\s*([0-9一二三四五六七八九十]+)\s*周", part)
        if m:
            v = m.group(1)
            return f"W{CN_NUM.get(v, v):02d}" if v in CN_NUM else f"W{int(v):02d}"
    return "W00"


JUNK_DIRS = {"DG6201829_x64", "DiskGenius"}


def is_junk_path(rel: Path) -> bool:
    return any(part in JUNK_DIRS for part in rel.parts)


def cmd_report():
    files = [p for p in SRC.rglob("*") if p.is_file()]
    rows = []
    for p in files:
        rel = p.relative_to(SRC)
        ext = p.suffix.lower()
        kind = "doc" if ext in DOC_EXT else ("junk" if ext in JUNK_EXT else "other")
        if is_junk_path(rel):
            kind = "junk"
        rows.append({
            "path": str(p),
            "rel": str(rel).replace("\\", "/"),
            "week": week_no(rel),
            "ext": ext,
            "size": p.stat().st_size,
            "md5": md5(p),
            "norm": norm_name(p),
            "kind": kind,
        })

    # 按内容 hash 分组去重
    by_hash = {}
    for r in rows:
        if r["kind"] == "doc":
            by_hash.setdefault(r["md5"], []).append(r)

    dup_groups, keep, dropped = [], [], []
    for h, group in by_hash.items():
        group.sort(key=lambda r: (len(r["rel"]), r["week"]))
        keep.append(group[0])
        if len(group) > 1:
            dup_groups.append({"md5": h, "size": group[0]["size"],
                               "keep": group[0]["rel"],
                               "drop": [g["rel"] for g in group[1:]]})
            dropped.extend(group[1:])

    keep.sort(key=lambda r: (r["week"], r["rel"]))
    for i, r in enumerate(keep, 1):
        r["no"] = i
        r["key"] = f"{i:03d}_{norm_name(Path(r['path']))[:40]}"

    junk = [r for r in rows if r["kind"] == "junk"]
    other = [r for r in rows if r["kind"] == "other"]
    rep = {"source": str(SRC), "docs_total": len(by_hash) and sum(len(g) for g in by_hash.values()),
           "docs_keep": len(keep), "dups": dup_groups, "keep": keep,
           "docs_all": [r for r in rows if r["kind"] == "doc"],
           "junk": junk, "other": other}
    DATA.mkdir(exist_ok=True)
    REPORT.write_text(json.dumps(rep, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"原始文件 {len(rows)} 个 | 文献类 {rep['docs_total']} 个 | 去重后 {len(keep)} 篇")
    print(f"重复组 {len(dup_groups)} 组, 丢弃副本 {len(dropped)} 个:")
    for g in dup_groups:
        print(f"  keep {g['keep']}")
        for d in g["drop"]:
            print(f"   drop {d}")
    print(f"垃圾/其他: junk {len(junk)} 个, other {len(other)} 个")
    print(f"报告 -> {REPORT}")


def clean_text(t: str) -> str:
    t = t.replace("\r\n", "\n").replace("\r", "\n")
    t = re.sub(r"[\u00ad\uf0b7\uf0a7]", "", t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def extract_one(p: Path) -> tuple[str, dict]:
    ext = p.suffix.lower()
    meta = {}
    if ext == ".pdf":
        import pymupdf
        doc = pymupdf.open(str(p))
        meta["pages"] = doc.page_count
        meta["pdf_meta"] = {k: v for k, v in (doc.metadata or {}).items() if v}
        if doc.page_count == 0:
            doc.close()
            return "", {"pages": 0, "note": "PDF 损坏或 0 页"}
        parts = []
        for i, pg in enumerate(doc, 1):
            parts.append(f"\n## [第 {i} 页]\n\n" + pg.get_text("text"))
        doc.close()
        return clean_text("\n".join(parts)), meta
    if ext == ".docx":
        try:
            import docx
            d = docx.Document(str(p))
            parts = [par.text for par in d.paragraphs]
            for tb in d.tables:
                for row in tb.rows:
                    parts.append(" | ".join(c.text.strip() for c in row.cells))
            cp = d.core_properties
            meta["docx_meta"] = {"title": cp.title, "author": cp.author,
                                 "created": str(cp.created), "modified": str(cp.modified)}
            return clean_text("\n".join(parts)), meta
        except Exception as e:
            # 常见故障: 关系表里的 bookmark 缺失, python-docx 打开即报 KeyError
            # 兜底直接解 zip 读 word/document.xml
            import zipfile
            import html
            meta["fallback"] = f"raw-xml ({type(e).__name__})"
            with zipfile.ZipFile(p) as z:
                xml = z.read("word/document.xml").decode("utf-8", errors="replace")
            xml = xml.replace("</w:p>", "\n")
            xml = re.sub(r"(?s)<w:tab[^>]*/>", " ", xml)
            txt = html.unescape(re.sub(r"(?s)<[^>]+>", "", xml))
            return clean_text(txt), meta
    if ext == ".pptx":
        from pptx import Presentation
        pr = Presentation(str(p))
        parts = []
        for i, slide in enumerate(pr.slides, 1):
            parts.append(f"\n## 幻灯片 {i}\n")
            for sh in slide.shapes:
                if sh.has_text_frame and sh.text_frame.text.strip():
                    parts.append(sh.text_frame.text)
        return clean_text("\n".join(parts)), meta
    if ext in (".md", ".txt"):
        raw = p.read_bytes()
        for enc in ("utf-8", "gb18030", "utf-16"):
            try:
                return clean_text(raw.decode(enc)), meta
            except UnicodeDecodeError:
                continue
        return clean_text(raw.decode("utf-8", errors="replace")), meta
    if ext == ".caj":
        # CAJ 是知网私有容器, 无公开解析器; PDF 成分可从文件内抽取流试试
        return "", {"note": "CAJ 无法解析, 建议用 CAJViewer 另存为 PDF"}
    if ext in (".xlsx", ".xls"):
        return "", {"note": "表格暂不抽取"}
    if ext == ".epub":
        import zipfile
        import html
        parts = []
        with zipfile.ZipFile(p) as z:
            for n in z.namelist():
                if n.lower().endswith((".xhtml", ".html", ".htm")):
                    s = z.read(n).decode("utf-8", errors="replace")
                    s = re.sub(r"(?is)<(script|style).*?</\1>", " ", s)
                    parts.append(html.unescape(re.sub(r"(?s)<[^>]+>", " ", s)))
        return clean_text("\n".join(parts)), meta
    if ext == ".ipynb":
        nb = json.loads(p.read_text(encoding="utf-8", errors="replace"))
        parts = []
        for c in nb.get("cells", []):
            parts.append("".join(c.get("source", [])))
        return clean_text("\n\n".join(parts)), meta
    return "", {"note": f"跳过 {ext}"}


def cmd_extract():
    rep = json.loads(REPORT.read_text(encoding="utf-8"))
    TEXTDIR.mkdir(parents=True, exist_ok=True)
    ok = bad = 0
    for r in rep["keep"]:
        out = TEXTDIR / f"{r['key']}.txt"
        if out.exists() and out.stat().st_size > 0:
            ok += 1
            continue
        try:
            text, meta = extract_one(Path(r["path"]))
        except Exception as e:
            print(f"[fail] {r['rel']}: {type(e).__name__}: {e}")
            text, meta = "", {"error": f"{type(e).__name__}: {e}"}
        r["text_len"] = len(text)
        r["extract_meta"] = meta
        out.write_text(text, encoding="utf-8")
        if len(text) < 300:
            bad += 1
            print(f"[thin] {len(text):6d}  {r['rel']}  {meta.get('note','')}")
        else:
            ok += 1
    REPORT.write_text(json.dumps(rep, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"抽取完成: 可用 {ok} / 文本过少 {bad} / 共 {len(rep['keep'])}")


# ---------------------------- 生成卡片 ----------------------------

CARD_DIR = VAULT / "11 Imported Papers"
FULL_DIR = VAULT / "90 Sources" / "导入全文"
MISC_DIR = VAULT / "90 Sources" / "导入杂项"
ATT_DIR = VAULT / "_attachments" / "小样本学习论文"
MANIFEST = DATA / "ingest_manifest.json"
BATCH = "小样本学习论文"
TODAY = "2026-11-29"

BAD_CHARS = re.compile(r'[\\/:*?"<>|\r\n\t]')

FAMILY_KW = {
    "Metric-based": ["原型网络", "原型", "prototypical", "关系网络", "relation network",
                     "匹配网络", "matching network", "度量学习", "metric learning",
                     "马氏距离", "mahalanobis", "距离度量", "最近邻", "nearest neighbor",
                     "余弦相似", "cosine", "嵌入空间", "特征嵌入", "孪生", "siamese",
                     "对比损失", "contrastive loss", "triplet"],
    "Optimization-based": ["maml", "元学习", "meta-learning", "元训练", "初始化", "initialization",
                          "微调", "fine-tun", "参数高效", "peft", "lora", "adapter", "适配器",
                          "样本选择", "sample selection", "梯度", "gradient", "优化器",
                          "强化学习", "reinforcement", "元梯度", "meta-gradient", "课程学习"],
    "Model-based": ["上下文学习", "in-context", "icl", "提示调优", "prompt tuning", "提示学习",
                    "prompt", "记忆", "memory", "贝叶斯", "bayesian", "大模型", "llm",
                    "视觉语言模型", "vlm", "测试时适应", "test-time", "测试时提示",
                    "图神经网络", "graph neural", "注意力", "attention", "神经过程",
                    "自监督预训练", "冻结特征", "基础模型"],
    "Generation-based": ["生成", "generat", "扩散", "diffusion", "gan", "变分自动编码", "vae",
                        "数据增强", "augmentation", "合成样本", "synthes", "流匹配", "flow matching",
                        "插值", "hallucinat", "语义描述", "文本生成"],
}

DOMAIN_KW = {
    "三维点云": ["点云", "point cloud", "lidar", "三维"],
    "动作识别": ["动作识别", "骨架", "skeleton", "action recognition", "姿态估计", "手势"],
    "医疗健康": ["医疗", "医学", "诊断", "癫痫", "seizure", "疼痛", "pain", "eeg", "心电", "脑电",
               "影像诊断", "病理", "病人", "临床"],
    "机器人操作": ["机器人", "robot", "机械臂", "manipulat", "抓取", "grasp", "导航", "slam"],
    "物理推理": ["物理", "physics", "力场", "动力学", "仿真", "simulat"],
    "自动驾驶": ["自动驾驶", "驾驶", "autonomous driving", "车辆", "交通", "事故", "轨迹预测",
              "行人"],
    "软件工程": ["软件工程", "缺陷", "defect", "代码", "code", "bug", "程序修复", "日志", "需求"],
    "音频语音": ["语音", "speech", "音频", "audio", "声学", "说话人", "asr"],
}

RE_ABSTRACT_EN = re.compile(
    r"(?:^|\n)\s*A\s*B\s*S\s*T\s*R\s*A\s*C\s*T\b|(?:^|\n)\s*Abstract\b[^\n]{0,20}", re.I)
RE_STOP_EN = re.compile(r"\n\s*(?:1\s*[.、]?\s*Introduction|I\s*\.?\s+INTRODUCTION|"
                        r"Index\s+Terms|Keywords|Key\s+words|CCS\s+Concepts)", re.I)
RE_ABSTRACT_CN = re.compile(r"摘\s*要\s*[：:.．]?")
RE_STOP_CN = re.compile(r"关\s*键\s*词|Abstract|引\s*言|^1\s*[.、]?\s*绪\s*论|第一章", re.M)


def one_line(s: str, n: int = 200) -> str:
    s = re.sub(r"\s+", " ", (s or "")).strip()
    return s[:n]


def fm_escape(s: str) -> str:
    return s.replace('"', "'").replace("\n", " ").strip()


def slug(s: str, n: int = 40) -> str:
    s = BAD_CHARS.sub(" ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s[:n].strip(" .")


def grab_abstract(text: str) -> tuple[str, str]:
    """返回 (摘要, 关键词)。中英文都试, 取置信度高的那个。"""
    kw = ""
    m = re.search(r"关\s*键\s*词\s*[：:]\s*([^\n]{2,180})", text)
    if m:
        kw = one_line(m.group(1), 180)
    else:
        m = re.search(r"(?:Index\s+Terms|Key\s*words?)\s*[—\-–:]\s*([^\n]{5,300})", text, re.I)
        if m:
            kw = one_line(m.group(1), 300)

    # 英文摘要
    best = ""
    m = RE_ABSTRACT_EN.search(text[:8000])
    if m:
        start = m.end()
        rest = text[start:start + 4000]
        sm = RE_STOP_EN.search(rest)
        cand = rest[:sm.start()] if sm else rest[:2000]
        cand = one_line(cand, 2600)
        if len(cand) > 120:
            best = cand
    # 中文摘要
    m = RE_ABSTRACT_CN.search(text[:8000])
    if m:
        rest = text[m.end():m.end() + 3000]
        sm = RE_STOP_CN.search(rest)
        cand = rest[:sm.start()] if sm else rest[:1200]
        cand = one_line(cand, 1400)
        if len(cand) > 60 and len(cand) > len(best):
            best = cand
    # 去掉摘要里混进的页码标记/页眉
    best = re.sub(r"##\s*\[第\s*\d+\s*页\]", " ", best)
    best = re.sub(r"\s{2,}", " ", best).strip()
    return best, kw


MEANINGLESS = re.compile(r"^(paper|论文|论文源码|优化版|未命名|untitled|document|新建|无标题|"
                         r"microsoft word|starter|新建文本文档|数学建模论文)\b", re.I)
TITLE_SKIP = re.compile(r"^(##\s*\[第\s*\d+\s*页\]|arXiv:|分类号|UDC|学校代码|单位代码|学号|密级|"
                        r"中图分类号|博士学位论文|硕士学位论文|学位论文|本科毕业论文|"
                        r"摘\s*要\s*$|Abstract\s*$|IEEE|Proceedings|第\s*\d+\s*[卷期]|"
                        r"Vol\.|ISSN|DOI|收稿日期|网络出版|\d{4}\s*[，,]\s*\d+\s*[（(]|"
                        r"\[\d+\]|Published as a conference|MATHEMATICAL CONTEST|"
                        r".*培训课|.*竞赛培训|#+\s*(?:Introduction|引言|摘要|Abstract|目录|"
                        r"References|参考文献|Contents)\s*$|目\s*录\s*$)", re.I)
FORMULA = re.compile(r"[=∑∫√±×÷^]{2,}|\\frac|\\sum|_\{|\}\^")


def title_from_text(text: str) -> str:
    """从正文前几行找标题: 跳过期刊页眉/知网著录项/参考文献行/公式行"""
    for line in text.splitlines()[:40]:
        l = line.strip().lstrip("#").strip()
        if not l or TITLE_SKIP.search(l) or len(l) < 8 or len(l) > 200:
            continue
        letters = len(re.findall(r"[\u4e00-\u9fffA-Za-z]", l))
        if letters < len(l) * 0.5 or FORMULA.search(l):
            continue
        if l.endswith(("。", "；", "，", ",", ";", ":")):
            continue
        return l
    return ""


def md_title(text: str) -> str:
    """Markdown 文件优先取一级标题"""
    m = re.search(r"^#\s+(.{4,180})$", text, re.M)
    return m.group(1).strip() if m else ""


def pick_title(row: dict, text: str, meta: dict) -> str:
    if row["ext"] in (".ipynb", ".xls", ".xlsx", ".pptx"):
        st = Path(row["path"]).stem.strip(" _-")
        if len(st) >= 4:
            return st
    if row["ext"] == ".md":
        t = md_title(text)
        if t:
            return t
    pm = (meta.get("pdf_meta") or {})
    cand = one_line(pm.get("title") or "")
    if (len(cand) >= 10 and not MEANINGLESS.match(cand)
            and not re.search(r"\.(dvi|tex|doc|docx|pdf)$", cand, re.I)
            and cand.lower() not in ("untitled", "document")):
        return cand
    # 文件名里的中文标题通常最准 (知网下载件 "标题_作者.pdf")
    stem = re.sub(r"[（(]\s*(备份|副本|\d+)\s*[)）]", "", Path(row["path"]).stem).strip(" _-")
    if re.search(r"[\u4e00-\u9fff]", stem) and len(stem) >= 10 and not MEANINGLESS.match(stem):
        base = re.sub(r"_[^_]{2,6}$", "", stem)
        return base if len(base) >= 10 else stem
    t = title_from_text(text)
    if t:
        return t
    if len(stem) >= 8 and not re.fullmatch(r"[\d.]+v?\d*", stem):
        return stem.replace("_", " ").strip()
    lines = [l.strip() for l in text.splitlines()[:40] if l.strip()]
    if lines:
        return max(lines[:12], key=len)[:180]
    return stem


def pick_authors(row: dict, title: str, text: str, meta: dict) -> list[str]:
    pm = (meta.get("pdf_meta") or {})
    a = one_line(pm.get("author") or "")
    if a and len(a) > 2 and "unknown" not in a.lower():
        parts = [x.strip() for x in re.split(r"[;,、]| and ", a) if x.strip()]
        if 1 <= len(parts) <= 8:
            return parts
    stem = Path(row["path"]).stem
    m = re.search(r"_([\u4e00-\u9fff]{2,4})$", stem)
    if m:
        return [m.group(1)]
    # 英文: 标题下一行的姓名串
    idx = text.find(title[:30]) if title else -1
    if idx >= 0:
        tail = text[idx + len(title):idx + len(title) + 600].splitlines()
        for l in tail[:8]:
            l = l.strip()
            if re.match(r"^[A-Z][A-Za-z.\-']+(\s+[A-Z][A-Za-z.\-']+){1,8}(\s*[*,0-9†‡]+)?$", l):
                return [x.strip(" *†‡0123456789,") for x in
                        re.split(r",|\band\b", l) if x.strip()][:8]
    return []


def pick_year(text: str, meta: dict, arxiv: str) -> int | None:
    if arxiv:
        m = re.match(r"(\d{2})(\d{2})", arxiv)
        if m and 3 <= int(m.group(2)) <= 12:
            return 2000 + int(m.group(1))
    head = text[:8000]
    for pat in (r"收稿日期[：:]\s*(20[0-2]\d)", r"(20[0-2]\d)\s*年\s*\d{1,2}\s*月",
                r"(20[0-2]\d)\s*[，,]\s*\d+\s*[（(]\s*\d+\s*[)）]",
                r"(20[0-2]\d)\s*年\s*第\s*\d+\s*期"):
        m = re.search(pat, head)
        if m:
            return int(m.group(1))
    d = (meta.get("pdf_meta") or {}).get("creationDate") or ""
    m = re.search(r"(20[0-2]\d)", d)
    if m:
        return int(m.group(1))
    dm = (meta.get("docx_meta") or {})
    m = re.search(r"(20[0-2]\d)", dm.get("created") or "")
    if m:
        return int(m.group(1))
    return None


def pick_family(text: str, title: str) -> str:
    blob = (title + " " + text[:12000]).lower()
    score = {}
    for fam, kws in FAMILY_KW.items():
        s = 0
        for k in kws:
            s += blob.count(k.lower())
        score[fam] = s
    fam, s = max(score.items(), key=lambda kv: kv[1])
    return fam if s >= 3 else ""


def pick_domains(text: str, title: str) -> list[str]:
    blob = (title + " " + text[:15000]).lower()
    out = []
    for d, kws in DOMAIN_KW.items():
        if sum(blob.count(k.lower()) for k in kws) >= 3:
            out.append(d)
    return out


def classify_doc(row: dict, text: str) -> tuple[str, str]:
    """区分研究论文与参考资料: 决定卡片放哪个目录、用什么 type"""
    ext, n = row["ext"], len(text)
    if ext in (".xls", ".xlsx"):
        return "misc", "数据表"
    if ext == ".ipynb":
        return "misc", "代码 Notebook"
    if ext == ".pptx":
        return "misc", "汇报 PPT"
    if ext == ".doc":
        return "misc", "Word 旧格式（未抽文本）"
    if ext == ".caj":
        return "paper", "CNKI 文献（CAJ 原件，未抽文本）"
    if n < 300:
        return "misc", "短文本片段" if ext in (".txt", ".md") else "无文本层/损坏原件"
    # 只把「整份文件就是文献条目」的导出清单认出来: 开头连续几行都是 [n]xxx[J]
    head = [l.strip() for l in text.splitlines() if l.strip()][:3]
    if len(head) >= 2 and all(re.match(r"^\[\d+\]\s*\S", l) and
                              re.search(r"\[(?:J|D|C|M|J/OL|EB/OL)\]", l) for l in head):
        return "misc", "参考文献导出清单"
    if (re.search(r"摘\s*要|Abstract|ABSTRACT", text[:5000])
            or re.search(r"^\s*#*\s*(引\s*言|Introduction)\s*$", text[:9000], re.M)):
        return "paper", "研究论文"
    return "misc", "文档/笔记"


def cmd_cards():
    rep = json.loads(REPORT.read_text(encoding="utf-8"))
    rows = rep["keep"]
    for r in rows:
        f = TEXTDIR / f"{r['key']}.txt"
        r["text"] = f.read_text(encoding="utf-8", errors="replace") if f.exists() else ""

    # 同一篇文献的不同格式副本 (caj/pdf、docx/pdf) 只建一张卡;
    # 但中文译本单独建卡 (中文检索价值高)
    TRANS_KW = ("译文", "全文翻译", "中文翻译", "中译")

    def is_trans(r):
        return any(k in Path(r["rel"]).name for k in TRANS_KW)

    groups = {}
    for r in rows:
        groups.setdefault(r["norm"], []).append(r)
    primaries, redundant = [], []
    for norm, g in groups.items():
        g.sort(key=lambda r: (len(r["text"]), -len(r["rel"])), reverse=True)
        trans = [r for r in g if is_trans(r)]
        normal = [r for r in g if not is_trans(r)]
        primaries.extend(normal[:1] or trans[:1])
        redundant.extend(normal[1:])
        if normal and trans:
            primaries.extend(trans[:1])
            redundant.extend(trans[1:])
        elif trans and not normal:
            redundant.extend(trans[1:])

    # 先把所有文献类原件都归档 (含未建卡的重复版本), 保证一个不丢
    for r in rep["docs_all"]:
        dst = ATT_DIR / Path(r["rel"])
        dst.parent.mkdir(parents=True, exist_ok=True)
        if not dst.exists():
            shutil.copy2(r["path"], dst)

    primaries.sort(key=lambda r: (r["week"], r["rel"]))
    for d in (CARD_DIR, FULL_DIR, MISC_DIR):
        d.mkdir(parents=True, exist_ok=True)

    used = set()
    manifest, skipped = [], []
    for i, r in enumerate(primaries, 1):
        text = r["text"]
        meta = r.get("extract_meta") or {}
        title = pick_title(r, text, meta)
        title = title.strip().strip("*").strip("_").strip()
        if is_trans(r) and not title.startswith("（中译）"):
            title = "（中译）" + title
        abstract, keywords = grab_abstract(text)
        arxiv = ""
        m = re.search(r"arXiv:\s*(\d{4}\.\d{4,5})(v\d+)?", text) or \
            re.search(r"\b(\d{4}\.\d{4,5})(v\d+)?\b", Path(r["rel"]).name)
        if m:
            arxiv = m.group(1)
        year = pick_year(text, meta, arxiv)
        is_cn_thesis = bool(re.search(r"学位论文|指导教师|培养单位|学科专业", text[:6000]))
        ext = r["ext"]
        if arxiv:
            venue, status = f"arXiv 预印本 (arXiv:{arxiv})", "preprint"
        elif is_cn_thesis:
            venue, status = "CNKI 学位论文", "thesis"
        elif ext in (".caj",):
            venue, status = "CNKI 文献（CAJ 原件，未抽文本）", "unknown"
        elif ext == ".docx":
            venue, status = "本地文档（自撰/翻译稿）", "draft"
        elif ext == ".pptx":
            venue, status = "本地 PPT", "draft"
        elif re.search(r"中文|期刊|学报|Vol\.|第\s*\d+\s*卷", text[:3000]):
            venue, status = "中文期刊/会议", "published"
        else:
            venue, status = "本地文献", "unknown"

        family = pick_family(text, title)
        # 数模/课程论文不是小样本学习研究, 别硬塞进四条技术路线
        if re.search(r"问题重述|模型假设|符号说明|灵敏度分析|数学建模竞赛|问题一的|问题二", text[:25000]):
            family = ""
        domains = pick_domains(text, title)
        # key_finding: 摘要里的第一/二句, 原文直引, 不做改写
        kf = ""
        if abstract:
            sents = re.split(r"(?<=[。.!?])\s*", abstract)
            full = one_line(" ".join(sents[:2]), 400)
            if len(full) > 150:
                cut = max(full.rfind("。"), full.rfind(". "))
                kf = full[:cut + 1] if cut > 40 else full[:150].rstrip() + "…"
            else:
                kf = full
        if not kf:
            kf = "（未抽到摘要，见原件）"

        base = f"{i:03d} {slug(title) or 'untitled'}"
        while base in used:
            base += "·"
        used.add(base)

        # 附件
        att_rel = Path(r["rel"])
        att_dst = ATT_DIR / att_rel
        att_dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(r["path"], att_dst)
        att_link = str(att_dst.relative_to(VAULT)).replace("\\", "/")

        # 全文 md
        head = (f"---\ntype: source\ntitle: \"全文：{fm_escape(title)}\"\n"
                f"paper: \"[[{base}]]\"\nsource_file: \"{r['rel']}\"\nchars: {len(text)}\n"
                f"created: {TODAY}\n---\n\n# 全文：{title}\n\n"
                f"> [!warning] 自动抽取\n> 由 `tools/ingest_batch.py` 从原件抽取，未校对；"
                f"公式、表格、图注可能丢失或错位。原件：`{r['rel']}`\n\n")
        body = text if text.strip() else "（该格式无法抽取文本，仅保留原件，见附件）\n"
        if not text.lstrip().startswith("## ["):
            body = "## 正文\n\n" + body
        (FULL_DIR / f"{base}.md").write_text(head + body, encoding="utf-8")

        # 卡片
        au = ", ".join(f'"{fm_escape(a)}"' for a in pick_authors(r, title, text, meta))
        fam_link = f"[[{ {'Metric-based': 'Metric-based 度量学习', 'Optimization-based': 'Optimization-based 优化基础', 'Model-based': 'Model-based 模型与上下文', 'Generation-based': 'Generation-based 生成式增强'}[family] }]]" if family else "—（待归类）"
        dom_cell = "、".join(f"[[{d}]]" for d in domains) if domains else "—"
        wkdir = Path(r['rel']).parts[1] if len(Path(r['rel']).parts) > 1 else '—'
        cat, kind_label = classify_doc(r, text)
        out_dir = CARD_DIR if cat == "paper" else MISC_DIR

        if cat == "paper":
            card = f"""---
type: paper
title: "{fm_escape(title)}"
short: ""
authors: [{au}]
year: {year if year else ''}
venue: "{fm_escape(venue)}"
arxiv: "{arxiv}"
doi: ""
status: {status}
method_family: "{family}"
application: [{', '.join(f'"{d}"' for d in domains)}]
tags: [paper, import]
key_finding: "{fm_escape(kf)}"
source_file: "{r['rel']}"
import_batch: "{BATCH}"
text_chars: {len(text)}
created: {TODAY}
---

# {title}

> [!abstract] 一句话结论
> {kf}
>
> *（自动取自原文摘要首句，未经人工提炼；读完后请改写为你的判断）*

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 作者 | {", ".join(pick_authors(r, title, text, meta)) or "—"} |
| 出处 | {venue}{(" / " + str(year)) if year else ""} |
| 技术路线 | {fam_link} |
| 应用领域 | {dom_cell} |
| 原件 | [[{att_link}\\|打开原件]] |
| 全文 | [[{base}]] |
| 原始目录 | 科研/{wkdir} |

## 方法要点

> 自动入库，未做人工提炼。读后在此补 3–5 条。

## 摘要（原文）

{abstract or "（未抽到摘要段，可能是扫描件或版式特殊，请直接看原件）"}

## 关键词（原文）

{keywords or "—"}

## 我的笔记

## 关联

- 技术路线：{fam_link}
- 应用领域：{dom_cell}
- 同批次：[[导入总表 {TODAY}]]

## 溯源

- 原件路径：`{SRC}` → 已归档至 `{att_link}`
- 全文抽取：[[{base}]]（{len(text)} 字）
"""
        else:
            card = f"""---
type: source
title: "{fm_escape(title)}"
kind: "{kind_label}"
source_file: "{r['rel']}"
import_batch: "{BATCH}"
text_chars: {len(text)}
created: {TODAY}
---

# {title}

> [!info] 说明
> 该文件不是研究论文（类型：**{kind_label}**），只归档原件 + 抽取文本，供检索与溯源。

## 元信息

| 项 | 内容 |
| :--- | :--- |
| 类型 | {kind_label} |
| 原件 | [[{att_link}\\|打开原件]] |
| 全文 | [[{base}]] |
| 原始目录 | 科研/{wkdir} |

{("## 摘要（原文）" + chr(10) + chr(10) + abstract) if abstract else "## 摘要（原文）" + chr(10) + chr(10) + "—"}

## 我的笔记

## 关联

- 同批次：[[导入总表 {TODAY}]]

## 溯源

- 原件路径：`{SRC}` → 已归档至 `{att_link}`
- 全文抽取：[[{base}]]（{len(text)} 字）
"""
        (out_dir / f"{base}.md").write_text(card, encoding="utf-8")

        manifest.append({"no": i, "card": base, "title": title, "src": r["rel"],
                         "attachment": att_link, "text_chars": len(text),
                         "family": family, "domains": domains, "year": year,
                         "venue": venue, "arxiv": arxiv, "cat": cat,
                         "kind": kind_label})

    # 总表
    n_paper = sum(1 for e in manifest if e.get("cat") == "paper")
    lines = [f"---\ntype: index\ntitle: \"导入总表 {TODAY}\"\ntags: [index, import]\n"
             f"created: {TODAY}\n---\n\n# 导入总表 · {BATCH}（{TODAY}）\n",
             f"> 共 **{len(manifest)}** 个文件：研究论文 **{n_paper}** 篇 + 参考资料 "
             f"**{len(manifest) - n_paper}** 份。来自本地文件夹 `{SRC}`。\n"
             f"> 原件已镜像到 `vault/_attachments/{BATCH}/`（{len(rep['docs_all'])} 个文献文件，"
             f"含未单独建卡的重复版本），全文已抽成 Markdown 进检索索引。\n",
             "| # | 条目 | 年 | 路线 | 类型 | 周次 | 抽文 |",
             "| :-- | :--- | :-- | :--- | :--- | :-- | :-- |"]
    for e in manifest:
        wk = re.search(r"第[^/]+周|每天一读", e["src"])
        fam = (e["family"].split("-")[0] if e["family"] else "—")
        lines.append(f"| {e['no']} | [[{e['card']}]] | {e['year'] or '—'} | {fam} | "
                     f"{e['kind']} | {wk.group(0) if wk else '—'} | {e['text_chars'] or '—'} |")
    if redundant:
        lines.append("\n## 未入库的重复副本\n")
        for r in redundant:
            lines.append(f"- `{r['rel']}`（与主副本内容重复，已跳过）")
    (FULL_DIR / f"导入总表 {TODAY}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"生成卡片 {len(manifest)} 张 | 跳过重复副本 {len(redundant)} 个")
    for r in redundant:
        print(f"  跳过: {r['rel']}")
    nf = sum(1 for e in manifest if not e["family"])
    nt = sum(1 for e in manifest if not e["text_chars"])
    print(f"无技术路线归类 {nf} 篇 | 无文本 {nt} 篇 | 清单 -> {MANIFEST}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["report", "extract", "cards"])
    a = ap.parse_args()
    {"report": cmd_report, "extract": cmd_extract, "cards": cmd_cards}[a.cmd]()
