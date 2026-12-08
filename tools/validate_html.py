#!/usr/bin/env python3
"""共通ツール: 生成 HTML の検証（タグ整合 / 未変換 Markdown / 文字化け / SVG の XML 妥当性 / 外部依存 / アンカー整合）。

使い方（リポジトリ直下で）:
    python3 tools/validate_html.py gh-300/gh-300-study-guide.html
    python3 tools/validate_html.py dp-750/dp-750-study-guide.html
    python3 tools/validate_html.py sc-500/sc-500-study-guide.html
引数を省略すると gh-300/gh-300-study-guide.html を検証する。
"""
import re, sys
from html.parser import HTMLParser
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "gh-300" / "gh-300-study-guide.html"
src = path.read_text(encoding="utf-8")
errors, warns = [], []
VOID = {"meta", "br", "img", "input", "hr", "link", "path", "rect", "circle", "line", "stop"}

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.stack=[]; self.ids=[]; self.hrefs=[]; self.text=[]; self.skip=0
    def handle_starttag(self, t, a):
        d = dict(a)
        if "id" in d: self.ids.append(d["id"])
        if t == "a" and "href" in d: self.hrefs.append(d["href"])
        if t in ("script", "style", "svg", "pre", "code"): self.skip += 1
        if t not in VOID: self.stack.append((t, self.getpos()))
    def handle_startendtag(self, t, a):
        d = dict(a)
        if "id" in d: self.ids.append(d["id"])
    def handle_endtag(self, t):
        if t in VOID: return
        if t in ("script", "style", "svg", "pre", "code"): self.skip -= 1
        if not self.stack or self.stack[-1][0] != t:
            errors.append(f"tag mismatch: </{t}> at {self.getpos()} (open: {self.stack[-1] if self.stack else None})"); 
            # recover
            for k in range(len(self.stack)-1, -1, -1):
                if self.stack[k][0] == t: del self.stack[k:]; break
            return
        self.stack.pop()
    def handle_data(self, d):
        if not self.skip: self.text.append(d)

p = P(); p.feed(src); p.close()
if p.stack: errors.append(f"unclosed tags: {p.stack[:5]}")
text = "\n".join(p.text)
# 未変換 Markdown
for pat, name in [(r"\*\*", "bold marker **"), (r"^[ \t]*#{1,6}[ \t]+\S", "heading #"), (r"\|\s*-{3,}", "table separator"),
                  (r"```", "code fence"), (r"\[!\w+\]", "callout marker"), (r"<!--", "comment"), (r"\[NEW\]", "NEW marker")]:
    for m in re.finditer(pat, text, flags=re.M):
        errors.append(f"unconverted markdown ({name}): ...{text[max(0,m.start()-30):m.end()+30]!r}")
# 文字化け
for pat in ["\ufffd", "ã", "â€", "Ã"]:
    if pat in src: errors.append(f"mojibake candidate: {pat!r}")
if '<meta charset="utf-8">' not in src: errors.append("missing utf-8 meta")
# 外部依存
for m in re.finditer(r'<(script|link|img|iframe)[^>]+(src|href)="(https?:)?//', src):
    errors.append(f"external resource: {m.group(0)[:80]}")
if "@import" in src or "url(http" in src: errors.append("external CSS reference")
# SVG
svgs = re.findall(r"<svg\b.*?</svg>", src, flags=re.S)
for i, s in enumerate(svgs):
    try:
        root = ET.fromstring(s)
        if not root.get("viewBox"): errors.append(f"svg#{i} missing viewBox")
        if not root.get("aria-label"): warns.append(f"svg#{i} missing aria-label")
    except ET.ParseError as e:
        errors.append(f"svg#{i} XML error: {e}")
# アンカー
ids = set(p.ids)
dup = {x for x in p.ids if p.ids.count(x) > 1}
if dup: errors.append(f"duplicate ids: {sorted(dup)[:5]}")
for h in p.hrefs:
    if h.startswith("#") and h[1:] not in ids: errors.append(f"broken anchor {h}")
chapters = len(re.findall(r'<section class="chapter"', src))
print(f"file={path.name} bytes={len(src):,} chapters={chapters} svgs={len(svgs)} tables={src.count('<table')} "
      f"callouts={src.count('class=\"callout')} code_blocks={src.count('<pre class=\"code\"')} checkboxes={src.count('type=\"checkbox\"')} anchors={len([h for h in p.hrefs if h.startswith('#')])}")
for w in warns: print("WARN", w)
for e in errors: print("ERROR", e)
print("RESULT:", "OK" if not errors else f"{len(errors)} error(s)")
sys.exit(1 if errors else 0)
