#!/usr/bin/env python3
"""共通ツール: 学習ガイド（Markdown 正本 → 閲覧用の単一 HTML）の変換処理と画面（CSS / JS）。

gh-300 / dp-750 / sc-500 の各 `scripts/build_html.py` から読み込んで使う（標準ライブラリのみ）。

- SVG 図の共通部品: FONT, _box, _t, _arrow, svg
- Markdown 変換: convert(md) -> (meta, body, toc)、inline, convert_block
- 図の登録: FIGS（<!-- fig:NAME --> で参照）。各試験のスクリプトが自分の図を登録する
- 画面: CSS は tools/guide.css（デザイン案 A: Microsoft Learn 風ドキュメント）、
  JS は tools/guide.js。どちらもビルド時に読み込んで HTML に埋め込む（出力は単一ファイル）
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _read(name: str) -> str:
    return (HERE / name).read_text(encoding="utf-8")

# ---------------------------------------------------------------- SVG figures
FONT = "font-family=\"'Hiragino Sans','Hiragino Kaku Gothic ProN','Noto Sans CJK JP','Noto Sans JP','Yu Gothic',Meiryo,sans-serif\""


def _box(x, y, w, h, fill, stroke, rx=10):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'


def _t(x, y, s, size=15, weight="normal", fill="#1f2937", anchor="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{html.escape(s)}</text>'


def _arrow(x1, y1, x2, y2, color="#64748b"):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2.5" marker-end="url(#ah)"/>'


DEFS = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
        'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#64748b"/></marker></defs>')


_SVG_COUNT = [0]


def svg(w, h, body, label):
    _SVG_COUNT[0] += 1
    mid = f"ah{_SVG_COUNT[0]}"  # 図ごとに矢印マーカー ID を一意にする
    defs = DEFS.replace('id="ah"', f'id="{mid}"')
    body = body.replace("url(#ah)", f"url(#{mid})")
    return (f'<svg class="fig" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}" '
            f'xmlns="http://www.w3.org/2000/svg" {FONT}>{defs}{body}</svg>')


# ---------------------------------------------------------------- Markdown
CALLOUTS = {"TRAP": ("trap", "ひっかけ注意"), "TIP": ("tip", "ヒント"), "NOTE": ("note", "メモ"),
            "WARN": ("warn", "要確認"), "CHECK": ("check", "チェック")}


def inline(s: str) -> str:
    codes: list[str] = []

    def keep(m):
        codes.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00{len(codes)-1}\x00"

    s = re.sub(r"`([^`]+)`", keep, s)
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = s.replace("[NEW]", '<span class="new">2026更新</span>')
    s = re.sub(r"(https?://[^\s<）)|]+)", r'<a href="\1" target="_blank" rel="noopener">\1</a>', s)
    s = re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], s)
    return s


def slug(n: int, kind: str) -> str:
    return f"{kind}-{n}"


def parse_table(lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
    head, body = rows[0], rows[2:]
    out = ['<div class="tbl"><table><thead><tr>']
    out += [f"<th>{inline(c)}</th>" for c in head]
    out.append("</tr></thead><tbody>")
    for r in body:
        out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def parse_list(lines):
    """入れ子（2スペース単位）対応の箇条書き。継続行は直前の項目に連結する。"""
    items = []  # (depth, tag, text)
    for l in lines:
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", l)
        if m:
            items.append([len(m.group(1)) // 2, "ol" if m.group(2)[0].isdigit() else "ul", m.group(3)])
        elif items:
            items[-1][2] += " " + l.strip()

    def li(text):
        cb = re.match(r"^\[( |x)\]\s+(.*)$", text)
        if cb:
            chk = " checked" if cb.group(1) == "x" else ""
            return f'<li class="cb"><label><input type="checkbox"{chk}> {inline(cb.group(2))}</label>'
        return f"<li>{inline(text)}"

    def render(i, depth):
        tag = items[i][1]
        out = [f"<{tag}>"]
        while i < len(items) and items[i][0] >= depth:
            if items[i][0] > depth:
                sub, i = render(i, items[i][0])
                out.append(sub)
                continue
            if out[-1] != f"<{tag}>":
                out.append("</li>")
            out.append(li(items[i][2]))
            i += 1
        out.append(f"</li></{tag}>")
        return "".join(out), i

    html_out, i = [], 0
    while i < len(items):
        part, i = render(i, items[i][0])
        html_out.append(part)
    return "".join(html_out)


def convert(md: str):
    meta = {}
    if md.startswith("---\n"):
        end = md.index("\n---\n", 4)
        for line in md[4:end].splitlines():
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
        md = md[end + 5:]
    lines = md.splitlines()
    out, toc = [], []
    i, ch, sec = 0, 0, 0
    cur_chapter = None
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1
            continue
        if l.startswith("```"):
            lang = l[3:].strip()
            buf = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append(f'<pre class="code" data-lang="{html.escape(lang)}"><code>{html.escape(chr(10).join(buf))}</code></pre>')
            continue
        m = re.match(r"^<!--\s*fig:(\w+)\s*-->$", l.strip())
        if m:
            out.append(f'<figure>{FIGS[m.group(1)]()}</figure>')
            i += 1
            continue
        m = re.match(r"^<!--\s*badge:\s*(.+?)\s*\|\s*(.+?)\s*-->$", l.strip())
        if m:
            if cur_chapter is not None:
                toc[cur_chapter]["badge"] = (m.group(1), m.group(2))
                out.append(f'<div class="badges"><span class="b-weight">{html.escape(m.group(1))}</span>'
                           f'<span class="b-label">{html.escape(m.group(2))}</span></div>')
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", l)
        if m:
            lvl, text = len(m.group(1)), m.group(2)
            if lvl == 1:
                out.append(f'<header class="hero"><h1>{inline(text)}</h1>'
                           f'<p class="sub">{inline(meta.get("subtitle", ""))}</p>'
                           f'<p class="src">一次情報: {inline(meta.get("source", ""))}／参照日 {inline(meta.get("checked", ""))}</p></header>')
            elif lvl == 2:
                if ch or out:
                    out.append("</section>" if ch else "")
                aid = slug(ch, "ch")
                toc.append({"id": aid, "title": text, "badge": None, "subs": []})
                cur_chapter = len(toc) - 1
                out.append(f'<section class="chapter" id="{aid}"><h2>{inline(text)}</h2>')
                ch += 1
            else:
                sec += 1
                aid = slug(sec, "s")
                if lvl == 3 and cur_chapter is not None:
                    toc[cur_chapter]["subs"].append((aid, text))
                out.append(f'<h{lvl} id="{aid}">{inline(text)}</h{lvl}>')
            i += 1
            continue
        if l.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i][1:].lstrip() if len(lines[i]) > 1 else "")
                i += 1
            mm = re.match(r"^\[!(\w+)\]\s*(.*)$", buf[0])
            kind, label = CALLOUTS.get(mm.group(1), ("note", "メモ")) if mm else ("note", "メモ")
            title = mm.group(2) if mm and mm.group(2) else label
            body = buf[1:] if mm else buf
            inner = convert_block(body)
            out.append(f'<aside class="callout {kind}"><div class="ct"><span class="ck">{label}</span>{inline(title) if title != label else ""}</div>{inner}</aside>')
            continue
        if l.lstrip().startswith("|"):
            buf = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                buf.append(lines[i])
                i += 1
            out.append(parse_table(buf))
            continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", l):
            buf = []
            while i < len(lines) and lines[i].strip() and (re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]) or lines[i].startswith("  ")):
                buf.append(lines[i])
                i += 1
            out.append(parse_list(buf))
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|```|>|\||\s*[-*]\s|\s*\d+\.\s|<!--)", lines[i]):
            buf.append(lines[i].strip())
            i += 1
        if not buf:  # 未対応行は段落として出す（無限ループ防止）
            buf = [lines[i].strip()]
            i += 1
        cls = ' class="figcap"' if buf[0].startswith("図解の要点") else ""
        out.append(f"<p{cls}>{inline(' '.join(buf))}</p>")
    out.append("</section>")
    return meta, "".join(out), toc


def convert_block(lines):
    _, body, _ = convert("\n".join(lines))
    return body.replace("</section>", "")


# ---------------------------------------------------------------- 画面（CSS / JS）
CSS = _read("guide.css")
JS = _read("guide.js")
FIGS: dict = {}  # 各試験のスクリプトが自分の図を登録する
