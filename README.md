# 小样本学习 · 本地科研知识库

🌐 **在线官网**：<https://37of8og1zum90flzi2q.traesite.cn/> —— 论文卡片、技术路线、核心概念与阅读笔记，支持全文搜索。

一个**以 Markdown 为唯一事实来源**的科研知识库：Obsidian 里可读可写可看关系图谱，同时带一层 SQLite 混合检索（BM25 全文 + 向量语义），可通过命令行或本地网页查询，也能被 AI 直接调用。

种子内容：工作区那份《2024-2026 年小样本学习调研报告》里的 **27 篇论文**，拆成了 27 张论文卡片 + 4 条技术路线 + 50 个概念 + 8 个应用领域，共 89 个节点、539 条双链。

> **2026-11-30 清理记录**：移出全部数学建模竞赛类内容（烧结 / 板凳龙 / 烟幕 / 碳化硅 / 零碳园区 / 复杂网络 / 竞赛格式与数据）与重复副本，库内只保留论文、论文笔记与知识点。删除清单见 `kb_data/cleanup_targets.json`，原件整体备份在 `kb_data/_cleanup_backup_2026-11-30.zip`（134.8 MB），确认无误后可自行删除该备份。

---

## 最快上手

**双击 `启动知识库.bat`** → 浏览器自动打开知识库页面，不用开终端、不用记命令。

| 双击文件 | 作用 |
| :--- | :--- |
| `启动知识库.bat` | 启动服务并打开浏览器；若已在运行则直接打开页面（不重复起进程） |
| `导入新论文.bat` | 把新论文丢进 `收件箱/` 后双击它，自动建卡片 + 归档 + 更新索引 |
| `停止知识库.bat` | 停掉后台服务（想省内存时用；不点也会随关机结束） |
| `更新索引.bat` | 手动改过 `vault/` 里的笔记后，双击它把改动纳入检索 |

- 首次双击会自动补装 `flask` 依赖
- 启动失败时窗口里会给出可复制的排查命令；运行日志写在 `kb_data/server.log`
- 想要桌面图标：右键 `启动知识库.bat` → 发送到 → 桌面快捷方式（脚本按绝对路径定位，放哪都能跑）

---

## 一、三种用法

### 1. Obsidian（看关系、写笔记）

用 Obsidian 打开 **`vault/` 文件夹**（不是项目根目录）作为 vault。

打开后进 `🏠 首页.md`：

- **全部论文总表**：编号 / 年份 / 路线 / 核心结论，点标题跳卡片
- **按技术路线进入**：4 条路线的定义与本路线全部论文
- **概念索引**：50 个概念，每个都列出关联论文
- **关系图谱**（左侧栏）：蓝色=论文、紫色=方法、橙色=概念、绿色=领域

每张论文卡片的结构：

```
frontmatter (title/authors/arxiv/method_family/key_finding…)
  ├─ 一句话结论 (callout)
  ├─ 元信息表（作者、出处、路线、领域、报告位置）
  ├─ 方法要点（报告原文，含 LaTeX 公式）
  ├─ 我的笔记（留空，你写）
  ├─ 关联（技术路线 / 概念 / 领域 / 同路线论文，全是双链）
  └─ 溯源（标题级双链，一键跳回报告对应小节）
```

### 2. 本地网页（检索 + 阅读）

双击 **`启动知识库.bat`**；或用命令行：

```bash
python tools/server.py          # 默认 http://127.0.0.1:8765
```

页面功能：混合检索、类型/路线筛选、点开看渲染后的全文、点文中的 `[[概念]]` 直接跳转检索。
支持 `http://127.0.0.1:8765/?q=原型网络` 直接带查询参数打开。

### 3. 命令行 / 给 AI 用

```bash
# 自然语言混合检索
python tools/kb_search.py "原型网络在跨域场景下的效果"

# 结构化输出，供脚本或 LLM 消费
python tools/kb_search.py "后门攻击" --json

# 过滤
python tools/kb_search.py "样本选择" --type paper --family Optimization-based

# 只走全文，不加载模型（毫秒级）
python tools/kb_search.py "跨域" --no-semantic
```

AI 协作时，把 `--json` 的输出喂给模型即可，字段含 `path`（可回读原文）、`heading`、`snippet`、`matched_by`。

---

## 二、加新论文

### 收件箱（日常最省事）

把新论文丢进 **`收件箱/`**，双击 **`导入新论文.bat`**：

1. 双击 `导入新论文.bat`，窗口会告诉你"把论文拖进 收件箱"
2. 把 PDF / CAJ / DOCX / PPTX / MD 拖进去（可建子文件夹分类）
3. 回到窗口按回车 → 自动抽文本、建卡片、归档原件、更新索引
4. 完成后原件移到 `收件箱/_已导入/<批次>/`，收件箱清空等下批

它自动做的事：

- **按内容 md5 判重**：库里已有一模一样的文件直接跳过，不会重复建卡
- **编号接续**：从现有最大编号往下排（现在最大是 `080`，下一篇从 `081` 开始），不覆盖已有卡片
- 研究论文进 `11 Imported Papers/`，PPT / 数据表 / 代码等参考资料进 `90 Sources/导入杂项/`
- 每次导入在 `90 Sources/收件箱导入记录.md` 追加一条（时间 + 明细 + 跳过与失败清单）
- 原件镜像到 `vault/_attachments/收件箱/`（保留你在收件箱里的子目录结构）

命令行等价用法：

```bash
$PY tools/inbox_import.py             # 导入 + 更新索引
$PY tools/inbox_import.py --dry       # 只预演：告诉你每份会被怎么处理，不动任何文件
$PY tools/inbox_import.py --keep      # 导入后不移动原件
$PY tools/inbox_import.py --no-index  # 先不建索引（文件多时先导入、最后统一建）
```

### 手动加一篇（想自己写卡片）

1. 把 PDF 丢进 `vault/_attachments/`
2. 在 `vault/10 Papers/` 新建卡片，套用 `_templates/论文卡片.md`
3. 更新索引：

```bash
python tools/kb_index.py                # 增量（只处理改动过的文件）
python tools/kb_index.py --rebuild      # 全量重建
python tools/kb_index.py --no-vector    # 只建全文索引，不加载模型
```

索引按文件内容 hash 判断变化，**只重算改过的文件**，日常增量几秒完成。

### 批量导入整个文件夹

`tools/ingest_batch.py` 处理"手上已经有一堆 PDF/DOCX/PPT，要一次放进库"的场景：

```bash
PY="C:/Users/33617/.workbuddy/binaries/python/versions/3.13.12/python.exe"

$PY tools/ingest_batch.py report    # 清点 + 按内容 hash 去重, 出 kb_data/ingest_report.json
$PY tools/ingest_batch.py extract   # 抽 PDF/DOCX/PPTX/MD/EPUB 文本, 缓存到 kb_data/ingest_text/
$PY tools/ingest_batch.py cards     # 复制附件 + 生成卡片/全文 + 写导入总表
$PY tools/kb_index.py               # 最后统一建索引
```

产出：

- `vault/_attachments/<批次名>/` — 原件镜像（按原目录结构）
- `vault/11 Imported Papers/` — 研究论文卡片（`type: paper`）
- `vault/90 Sources/导入杂项/` — 非论文资料（PPT / 数据表 / 文献清单 / 代码，`type: source`）
- `vault/90 Sources/导入全文/` — 抽取的全文 Markdown（带 `## [第 N 页]` 分页标题，便于检索定位）
- `vault/90 Sources/导入全文/导入总表 <日期>.md` — 编号 / 年份 / 路线 / 类型 / 周次对照表
- `kb_data/ingest_manifest.json` — 机器可读清单（用于后续核对/回滚）

注意：

- 卡片字段全部**从原件抽取**，未做人工提炼；`key_finding` 取原文摘要首句，`method_family` 按关键词打分，所以只能当粗筛，写完笔记记得覆盖。
- 同一篇文献的多格式副本（caj/pdf、docx/pdf）只建一张卡，但**原件仍全部归档**；`导入总表` 末尾会列出"未建卡的重复副本"。
- `build_cards.py` 已停用（会删除 30/40 目录里的手工内容）。历史行为：只清空 `10 Papers / 20 Methods / 30 Concepts / 40 Domains / 90 Sources` 根目录下的文件，**不会动 `11 Imported Papers` 与 `90 Sources/导入*` 子目录**，两者可以共存。
- 源路径写在脚本顶部 `SRC`，换批次时改这一行即可。

---

## 三、目录结构

```
D:/aaafslearning_new/
├── 收件箱/                    ← 新论文丢这里，双击「导入新论文.bat」自动入库
├── 启动知识库.bat             ← 双击启动网页（最常用）
├── 导入新论文.bat             ← 双击导入收件箱里的文件
├── 停止知识库.bat             ← 双击停止后台服务
├── 更新索引.bat               ← 双击重建检索索引
├── vault/                     ← Obsidian vault（唯一事实来源）
│   ├── 🏠 首页.md
│   ├── 10 Papers/             27 张论文卡片
│   ├── 11 Imported Papers/    42 张批量导入的论文卡片
│   ├── 20 Methods/            4 条技术路线
│   ├── 30 Concepts/           50 个概念
│   ├── 40 Domains/            12 个应用领域（2026-11-30 新增 4 个）
│   ├── 50 Notes/              你自己写的笔记（关联后进图谱）
│   ├── 90 Sources/            原始调研报告 + 导入全文/导入杂项
│   ├── _templates/            论文 / 概念 / 笔记模板
│   └── _attachments/          PDF 等附件（含小样本学习论文/ 导入批次镜像）
├── tools/
│   ├── build_cards.py         旧生成器（会删 30/40 目录并覆盖首页，已加 --force 守卫，勿跑）
│   ├── ingest_batch.py        外部文件夹批量导入（清点/抽文本/建卡）
│   ├── inbox_import.py        收件箱增量导入（判重/建卡/归档/更新索引）
│   ├── kb_index.py            Markdown → SQLite 索引
│   ├── kb_search.py           混合检索 CLI
│   ├── server.py              本地网页服务
│   ├── make_launchers.py      重新生成根目录三个 .bat（改路径后跑它）
│   └── web/index.html         单页前端（零 CDN 依赖）
└── kb_data/
    ├── kb.sqlite3             索引库（可删，能重建）
    ├── models/                bge-small-zh-v1.5（91MB，离线可用）
    ├── papers.json            27 篇报告派生卡的元数据快照
    └── ingest_*.json          导入报告与清单
```

---

## 四、技术选择说明

| 决策 | 选择 | 理由 |
| :--- | :--- | :--- |
| 事实来源 | Markdown 文件 | Obsidian 可直接编辑，脚本可重建索引，库文件删了也不丢数据 |
| 全文检索 | SQLite FTS5 + jieba 分词 + unicode61 | trigram 分词器要求查询 ≥3 字符，「原型」「跨域」这类两字术语会漏检，必须走分词 |
| 语义检索 | fastembed + bge-small-zh-v1.5（512 维） | 只依赖 onnxruntime，不需要 2.5GB 的 torch；91MB 模型离线可用 |
| 向量存储 | SQLite BLOB + numpy 暴力相似度 | 几百到几万块规模下，矩阵乘比引入向量数据库更快更简单 |
| 结果融合 | RRF（倒数排名融合） | 不需要给两路分数做归一化，天然对分数尺度不敏感 |
| 网页渲染 | 后端极简 Markdown → HTML | 不依赖 CDN，断网可用 |

---

## 五、已知限制 / 故障排查

- **onnxruntime 版本**：装了 `1.20.1`。`1.32.0` 在本机 Python 3.13 下 `import` 直接段错误，**不要升级**。
- **HuggingFace 不通**：模型走 `HF_ENDPOINT=https://hf-mirror.com`（已在脚本里设默认值），模型已下载到 `kb_data/models/`。
- **pip 源**：清华源在本机代理下解析失败，用阿里源 `-i https://mirrors.aliyun.com/pypi/simple/`。
- **公式不渲染**：网页里 LaTeX 显示为等宽文本（零依赖的代价）；在 Obsidian 里正常渲染。
- **卡片内容**：全部摘自那份调研报告，未做推断性补充。27 篇均为 arXiv 预印本，`status: preprint`——写论文引用前需自行核实正式发表状态。

---

## 六、常用命令速查

```bash
PY="C:/Users/33617/.workbuddy/binaries/python/versions/3.13.12/python.exe"

$PY tools/build_indexes.py    # 重建论文索引 + 概念索引（改卡后跑）
$PY tools/build_route_pages.py # 重建 4 条路线页（改 method_family 后跑）
$PY tools/kb_clean_cards.py    # 卡片元数据清洗（幂等，可重复跑）
$PY tools/ingest_batch.py report   # 外部文件夹清点去重
$PY tools/kb_index.py         # 更新索引
$PY tools/server.py           # 启动网页（Ctrl+C 停止）
$PY tools/kb_search.py "..."  # 检索
```
