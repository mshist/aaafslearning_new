#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
server.py — 本地知识库网页界面

启动:  python tools/server.py
访问:  http://127.0.0.1:8765
"""
import html
import json
import re
import sys
from pathlib import Path

from flask import Flask, jsonify, request, send_file

ROOT = Path(__file__).resolve().parent.parent
VAULT = ROOT / "vault"
WEB = Path(__file__).resolve().parent / "web"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kb_search import search as kb_search  # noqa: E402

app = Flask(__name__)


# ------------------------- 极简 Markdown 渲染 -------------------------

def inline(s):
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\[\[([^\]]+)\]\]", r'<a class="wiki" data-q="\1">\1</a>', s)
    s = re.sub(r"(?<!\w)\$([^$\n]+)\$(?!\w)", r'<code class="tex">\1</code>', s)
    return s


def render_md(text):
    lines = text.splitlines()
    out, i = [], 0
    in_list = in_table = in_quote = False
    while i < len(lines):
        ln = lines[i]
        s = ln.rstrip()

        # 公式块
        if s.strip().startswith("$$"):
            buf = [s.strip()[2:]]
            if not s.strip().endswith("$$") or s.strip() == "$$":
                i += 1
                while i < len(lines) and "$$" not in lines[i]:
                    buf.append(lines[i]); i += 1
                if i < len(lines):
                    buf.append(lines[i].replace("$$", ""))
            else:
                buf = [s.strip().strip("$")]
            out.append(f'<pre class="formula">{html.escape(chr(10).join(buf).strip())}</pre>')
            i += 1
            continue

        # callout
        m = re.match(r"^>\s*\[!(\w+)\][-+]?\s*(.*)$", s)
        if m:
            kind, title = m.group(1), m.group(2)
            body = []
            i += 1
            while i < len(lines) and lines[i].startswith(">"):
                body.append(lines[i].lstrip("> ").strip())
                i += 1
            out.append(f'<div class="callout {kind}"><div class="callout-t">{html.escape(title)}</div>'
                       f'<div class="callout-b">{inline(" ".join(body))}</div></div>')
            continue

        if s.startswith("|"):
            if not in_table:
                rows = []
                while i < len(lines) and lines[i].startswith("|"):
                    cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                    if not re.match(r"^[-: ]+$", "".join(cells)):
                        rows.append(cells)
                    i += 1
                if rows:
                    th = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
                    trs = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
                                  for r in rows[1:])
                    out.append(f"<table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>")
                continue
            i += 1
            continue

        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            if in_list:
                out.append("</ul>"); in_list = False
            lvl = len(m.group(1))
            out.append(f"<h{min(lvl,6)}>{inline(m.group(2))}</h{min(lvl,6)}>")
            i += 1
            continue

        if re.match(r"^\s*[-*+]\s+", s):
            if not in_list:
                out.append("<ul>"); in_list = True
            out.append(f"<li>{inline(re.sub(r'^\s*[-*+]\s+', '', s))}</li>")
            i += 1
            continue
        if in_list:
            out.append("</ul>"); in_list = False

        if s.startswith(">"):
            out.append(f"<blockquote>{inline(s.lstrip('> '))}</blockquote>")
            i += 1
            continue

        if not s.strip():
            i += 1
            continue

        out.append(f"<p>{inline(s)}</p>")
        i += 1

    if in_list:
        out.append("</ul>")
    return "\n".join(out)


# ------------------------- 路由 -------------------------

@app.route("/")
def index():
    return send_file(WEB / "index.html")


@app.route("/api/search")
def api_search():
    q = request.args.get("q", "").strip()
    if not q:
        return jsonify({"query": "", "count": 0, "results": []})
    k = min(int(request.args.get("k", 20)), 50)
    ftype = request.args.get("type") or None
    family = request.args.get("family") or None
    nice = os_semantic(request)
    try:
        res = kb_search(q, k, ftype, family, nice)
        return jsonify({"query": q, "count": len(res), "results": res})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def os_semantic(req):
    return req.args.get("sem", "1") != "0"


@app.route("/api/doc")
def api_doc():
    rel = request.args.get("path", "").replace("\\", "/")
    if rel.startswith("vault/"):
        rel = rel[6:]
    target = (VAULT / rel).resolve()
    if not str(target).startswith(str(VAULT.resolve())) or not target.exists() or target.suffix != ".md":
        return jsonify({"error": "invalid path"}), 400
    raw = target.read_text(encoding="utf-8", errors="replace")
    # 拆 frontmatter
    fm, body = {}, raw
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", raw, re.S)
    if m:
        body = raw[m.end():]
        for line in m.group(1).splitlines():
            mm = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
            if mm:
                fm[mm.group(1)] = mm.group(2).strip().strip('"')
    return jsonify({"path": rel, "frontmatter": fm, "html": render_md(body)})


@app.route("/api/stats")
def api_stats():
    import sqlite3
    con = sqlite3.connect(ROOT / "kb_data" / "kb.sqlite3")
    rows = con.execute("SELECT dtype, COUNT(*) FROM docs GROUP BY dtype ORDER BY 2 DESC").fetchall()
    fams = con.execute("SELECT family, COUNT(*) FROM docs WHERE family<>'' GROUP BY family ORDER BY 2 DESC").fetchall()
    total_doc = con.execute("SELECT COUNT(*) FROM docs").fetchone()[0]
    total_chunk = con.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
    total_vec = con.execute("SELECT COUNT(*) FROM vectors").fetchone()[0]
    con.close()
    return jsonify({"docs": total_doc, "chunks": total_chunk, "vectors": total_vec,
                    "by_type": rows, "by_family": fams})


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    # 双击启动（pythonw）时没有控制台，输出会丢；落到日志文件便于排错
    if sys.stdout is None or sys.stderr is None:
        log = open(ROOT / "kb_data" / "server.log", "a", buffering=1, encoding="utf-8")
        sys.stdout = sys.stdout or log
        sys.stderr = sys.stderr or log
    print(f"知识库网页: http://127.0.0.1:{port}")
    app.run(host="127.0.0.1", port=port, debug=False, threaded=True)
