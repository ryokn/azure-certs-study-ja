#!/usr/bin/env python3
"""GH-300 dialogue explainer video renderer (VOICEVOX + HTML->PNG via headless Chrome + Pillow + ffmpeg).

Usage: python3 render.py scripts/ep01.md OUT.mp4 [--work DIR] [--slides-only] [--no-endcard]

Script format (see scripts/*.md):
  @episode: 第1回 | タイトル           (episode-level, before first scene)
  ## SCENE: スライドタイトル            (one scene = one slide title)
  @split                            (two panels: left/right)
  @panel L: タグ | 見出し            (role header of a panel; tag e.g. 図解/比較表/画面イメージ)
  @panel R: タグ | 見出し
  ```html L  /  ```html R            (visual body of panel L / R)
  [L] めたん: セリフ                  ([L]/[R] = which panel is "いまココ"; [B] = both / no focus)
  @view L: name                     (from here on, show the L panel's <template data-variant="name">)
"""
import argparse, hashlib, json, os, re, subprocess, sys, wave, urllib.request, urllib.parse, html as htmlmod
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1280, 720
TOP_H = 520                      # slide area height (bottom band for characters/subtitles)
FONT_R = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
JP = 0
SPEAKERS = {
    "ずんだもん": {"id": 3, "color": (110, 180, 60), "name": "ずんだもん"},
    "めたん":     {"id": 2, "color": (214, 84, 150), "name": "四国めたん"},
}
ALIASES = {"四国めたん": "めたん", "ずんだ": "ずんだもん"}
SPEED = 1.5
GAP = 0.16
SCENE_GAP = 0.35
ENDCARD_SEC = 4.0
CREDIT = "VOICEVOX:ずんだもん / VOICEVOX:四国めたん"
NAVY = (27, 34, 51)

_fc = {}
def font(size, bold=False):
    k = (size, bold)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FONT_B if bold else FONT_R, size, index=JP)
    return _fc[k]

# ---------------- parsing ----------------
RUBY = re.compile(r"\{([^|{}]+)\|([^{}]+)\}")
def disp(t): return RUBY.sub(lambda m: m.group(1), t)
def yomi(t): return RUBY.sub(lambda m: m.group(2), t)

def parse(path):
    meta, scenes, cur = {}, [], None
    lines = open(path, encoding="utf-8").read().splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        m = re.match(r"^```html\s*([LR])\s*$", line)
        if m:
            side = m.group(1); buf = []; i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i]); i += 1
            cur["html"][side] = "\n".join(buf); i += 1; continue
        if line.startswith("## SCENE:"):
            cur = {"title": line[9:].strip(), "split": False, "panel": {}, "html": {}, "lines": []}
            scenes.append(cur); i += 1; continue
        s = line.strip()
        if not s or s.startswith("<!--"):
            i += 1; continue
        m = re.match(r"^@(\w+)(?:\s+([LRB]))?\s*:\s*(.*)$", s)
        if m:
            k, side, v = m.group(1), m.group(2), m.group(3).strip()
            if cur is None or k in ("episode", "chapter"):
                meta[k] = v
            elif k == "panel":
                cur["panel"][side] = [x.strip() for x in v.split("|", 1)]
            elif k == "view":
                cur["lines"].append(("view", side, v))
            else:
                meta[k] = v
            i += 1; continue
        if s == "@split":
            cur["split"] = True; i += 1; continue
        m = re.match(r"^\[([LRB])\]\s*(\S+?)[:：]\s*(.+)$", s)
        if m:
            spk = ALIASES.get(m.group(2), m.group(2))
            if spk not in SPEAKERS: sys.exit(f"unknown speaker: {m.group(2)}")
            cur["lines"].append(("line", m.group(1), spk, m.group(3).strip())); i += 1; continue
        sys.exit(f"unparsed line {i+1}: {line}")
    return meta, scenes

# ---------------- TTS ----------------
def tts(engine, text, spk, cache):
    key = hashlib.sha1(f"{spk}|{SPEED}|{text}".encode()).hexdigest()[:16]
    out = os.path.join(cache, f"{key}.wav")
    if os.path.exists(out) and os.path.getsize(out) > 100:
        return out
    sid = SPEAKERS[spk]["id"]
    q = urllib.request.urlopen(urllib.request.Request(
        f"{engine}/audio_query?" + urllib.parse.urlencode({"text": text, "speaker": sid}), method="POST")).read()
    qj = json.loads(q)
    qj["speedScale"] = SPEED
    qj["prePhonemeLength"] = 0.05
    qj["postPhonemeLength"] = 0.05
    qj["outputSamplingRate"] = 48000
    wav = urllib.request.urlopen(urllib.request.Request(
        f"{engine}/synthesis?speaker={sid}", data=json.dumps(qj).encode(),
        headers={"Content-Type": "application/json"}, method="POST")).read()
    open(out, "wb").write(wav)
    return out

def wav_info(p):
    with wave.open(p) as w:
        return w.getnframes() / w.getframerate(), w.getframerate(), w.getnchannels(), w.getsampwidth()

# ---------------- slide HTML ----------------
CSS = r"""
*{box-sizing:border-box}
html,body{margin:0;padding:0;width:1280px;height:520px;overflow:hidden;background:#1b2233;
 font-family:'Noto Sans CJK JP','Noto Sans JP',sans-serif;color:#1b2233}
.card{position:absolute;left:16px;top:12px;width:1248px;height:500px;background:#fbfbf8;border-radius:14px;overflow:hidden}
.tbar{height:62px;background:#2f6f4f;color:#fff;display:flex;align-items:center;padding:0 22px 0 28px}
.tbar .ep{font-size:19px;font-weight:700;background:#1f4d36;border-radius:18px;padding:4px 14px;margin-right:16px;white-space:nowrap}
.tbar .tt{font-size:34px;font-weight:700;white-space:nowrap;flex:1}
.tbar .pg{font-size:22px;font-weight:700;background:#1f4d36;border-radius:20px;padding:5px 18px;white-space:nowrap}
.body{position:absolute;left:0;right:0;top:62px;bottom:0;padding:12px 14px 12px 14px;display:flex;gap:14px}
.panel{position:relative;flex:1;border-radius:12px;border:3px solid #c9d3cc;background:#fff;display:flex;flex-direction:column;overflow:hidden;min-width:0}
.panel.dark{background:#1e1e2e;border-color:#2b2f45;color:#e6e9f5}
.ph{display:flex;align-items:center;padding:8px 14px 6px 14px;border-bottom:2px solid #e3e7ea;min-height:48px}
.panel.dark .ph{border-bottom-color:#343a55}
.ph .tag{font-size:18px;font-weight:700;color:#fff;border-radius:8px;padding:3px 11px;margin-right:12px;white-space:nowrap;background:#2f8f5f}
.ph .lab{font-size:22px;font-weight:700;white-space:nowrap}
.pc{flex:1;position:relative;padding:12px 16px;min-height:0;overflow:hidden;font-size:24px;line-height:1.35}
.panel.focus{box-shadow:0 0 0 6px #ffb000;border-color:#ffb000;z-index:3}
.here{position:absolute;right:14px;top:-2px;background:#ffb000;color:#1b2233;font-weight:700;font-size:18px;border-radius:8px;padding:1px 12px;z-index:5}
/* generic content helpers */
.mono{font-family:'Geist Mono','DejaVu Sans Mono','Noto Sans Mono CJK JP',monospace}
b,strong{font-weight:700}
.hl{background:#fff1b8;border-radius:4px;padding:0 3px}
.ok{color:#15803d;font-weight:700}.ng{color:#dc2626;font-weight:700}.warn{color:#b45309;font-weight:700}
ul.b{margin:0;padding-left:1.1em} ul.b li{margin:4px 0}
table.t{border-collapse:collapse;width:100%;font-size:22px}
table.t th{background:#2f6f4f;color:#fff;padding:7px 8px;font-weight:700;text-align:center}
table.t td{padding:6px 8px;border-bottom:1px solid #d5d9de;text-align:center;vertical-align:middle}
table.t tr:nth-child(even) td{background:#f3f6f4}
table.t td.k{font-weight:700;color:#1f4d36;text-align:left}
table.t td.l{text-align:left}
/* mocks fill the panel content area completely */
.pc:has(> .ide), .pc:has(> .term), .pc:has(> .gh){padding:0}
.dots span:nth-child(1){background:#ff5f56}.dots span:nth-child(2){background:#ffbd2e}.dots span:nth-child(3){background:#27c93f}

/* ---- extra helpers ---- */
.ide .ed,.term .bd,.gh .ya{tab-size:2}
.fill{position:absolute;inset:0}
.mid{display:flex;align-items:center;justify-content:center;height:100%}
.col{display:flex;flex-direction:column;height:100%}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}
.cardx{border-radius:10px;border:2px solid #cbd5e1;padding:8px 10px;background:#fff}
.cardx .h{font-weight:700;font-size:22px;margin-bottom:2px}
.arrow-r{align-self:center;width:0;height:0;border-top:10px solid transparent;border-bottom:10px solid transparent;border-left:13px solid #6b7280;flex:none;margin:0 2px}
.hflow{display:flex;align-items:stretch;gap:6px;height:100%}
.hflow>.node{flex:1;display:flex;flex-direction:column;justify-content:center}
.badge{display:inline-block;border-radius:6px;padding:0 8px;font-size:16px;font-weight:700;background:#fde68a;color:#78350f;margin-left:6px;vertical-align:middle}
.new{display:inline-block;border-radius:6px;padding:0 7px;font-size:15px;font-weight:700;background:#dbeafe;color:#1e40af;margin-left:6px;vertical-align:middle}
.note{border-radius:8px;background:#fff7e0;border:2px solid #f59e0b;padding:6px 10px;font-size:20px}
.trap{border-radius:8px;background:#fef2f2;border:2px solid #f87171;padding:6px 10px;font-size:20px}
.tip{border-radius:8px;background:#ecfdf5;border:2px solid #34d399;padding:6px 10px;font-size:20px}
table.t{font-size:21px}
table.t td, table.t th{padding:5px 7px}
table.t.compact td, table.t.compact th{padding:2px 7px;line-height:1.3}
table.t td.k{white-space:nowrap}
.bar{display:flex;align-items:center;gap:8px;margin:5px 0}
.bar .nm{width:250px;font-size:21px;font-weight:700;text-align:right;line-height:1.2}
.bar .tr{flex:1;background:#eef2f7;border-radius:6px;height:40px;position:relative}
.bar .fl{height:100%;border-radius:6px;display:flex;align-items:center;justify-content:flex-end;padding-right:8px;color:#fff;font-weight:700;font-size:19px}
.tree{font-family:'Geist Mono','DejaVu Sans Mono','Noto Sans Mono CJK JP',monospace;font-size:19px;line-height:1.55;white-space:pre}
.lbl{font-size:17px;color:#475569}
.big{font-size:30px;font-weight:700}
.code{font-family:'Geist Mono','DejaVu Sans Mono','Noto Sans Mono CJK JP',monospace;background:#1e1e2e;color:#e6e9f5;border-radius:8px;padding:8px 12px;font-size:19px;line-height:1.45;white-space:pre}
.strike{text-decoration:line-through;color:#9ca3af}
.circ{display:inline-flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;background:#2f6f4f;color:#fff;font-weight:700;font-size:20px;margin-right:8px;flex:none}

/* IDE mock (VS Code dark) */
.ide{position:absolute;inset:0;background:#1e1e1e;color:#d4d4d4;display:flex;flex-direction:column;font-size:19px}
.ide .tb{height:32px;background:#323233;display:flex;align-items:center;padding:0 12px;font-size:15px;color:#ccc}
.ide .tb .dots span{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:6px}
.ide .tabs{height:32px;background:#252526;display:flex;font-size:15px}
.ide .tabs div{padding:6px 16px;border-right:1px solid #1e1e1e}
.ide .tabs .act{background:#1e1e1e;border-top:2px solid #4aa3ff}
.ide .main{flex:1;display:flex;min-height:0}
.ide .act-bar{width:44px;background:#333333}
.ide .side{width:170px;background:#252526;padding:8px 10px;font-size:15px;color:#bbb}
.ide .ed{flex:1;padding:8px 10px;font-family:'Geist Mono','DejaVu Sans Mono','Noto Sans Mono CJK JP',monospace;font-size:18px;line-height:1.5;white-space:pre;position:relative}
.ide .chat{width:40%;background:#252526;border-left:1px solid #3c3c3c;display:flex;flex-direction:column;font-size:17px}
.ide .chat .ch{padding:7px 12px;font-size:14px;letter-spacing:1px;color:#bbb;border-bottom:1px solid #3c3c3c}
.ide .chat .msgs{flex:1;padding:8px 10px;overflow:hidden}
.ide .msg{border-radius:8px;padding:7px 10px;margin:6px 0;line-height:1.4}
.ide .msg.u{background:#2d3b52;margin-left:30px}
.ide .msg.c{background:#2a2d2e;margin-right:20px}
.ide .inp{margin:6px 10px 10px 10px;border:1px solid #4aa3ff;border-radius:6px;padding:7px 10px;background:#3c3c3c;color:#eee}
.ide .status{height:24px;background:#007acc;color:#fff;font-size:13px;display:flex;align-items:center;padding:0 10px}
.ghost{color:#8a8a8a;font-style:italic}
.ln{color:#858585;display:inline-block;width:26px;text-align:right;margin-right:14px;user-select:none}
.kw{color:#c586c0}.fn{color:#dcdcaa}.st{color:#ce9178}.cm{color:#6a9955}.ty{color:#4ec9b0}.num{color:#b5cea8}
.inl{position:absolute;background:#252526;border:1px solid #454545;border-radius:6px;box-shadow:0 6px 18px #0008;padding:8px 12px;font-family:'Noto Sans CJK JP';font-size:17px}
.pop{background:#252526;border:1px solid #454545;border-radius:6px;padding:6px 0;display:inline-block;min-width:220px}
.pop div{padding:4px 12px;font-size:18px}
.pop .sel{background:#04395e}
.slash{color:#4fc1ff;font-weight:700}.at{color:#dcdcaa;font-weight:700}.hash{color:#c586c0;font-weight:700}
/* terminal mock */
.term{position:absolute;inset:0;background:#0d1117;color:#e6edf3;display:flex;flex-direction:column;
 font-family:'Geist Mono','DejaVu Sans Mono','Noto Sans Mono CJK JP',monospace;font-size:19px}
.term .tb{height:32px;background:#21262d;display:flex;align-items:center;padding:0 12px;font-size:15px;color:#aaa;font-family:'Noto Sans CJK JP'}
.term .tb .dots span{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:6px}
.term .bd{padding:10px 16px;line-height:1.45;white-space:pre-wrap;flex:1;overflow:hidden;font-size:16.5px}
.term .p{color:#7ee787}.term .dim{color:#8b949e}.term .y{color:#e3b341}.term .b{color:#79c0ff}.term .r{color:#ff7b72}.term .sel{background:#1f6feb;color:#fff}
/* GitHub settings mock */
.gh{position:absolute;inset:0;background:#fff;color:#1f2328;display:flex;flex-direction:column;font-size:17px}
.gh .top{height:40px;background:#24292f;color:#fff;display:flex;align-items:center;padding:0 14px;font-weight:700;font-size:17px}
.gh .top .logo{width:24px;height:24px;border-radius:50%;background:#fff;color:#24292f;display:inline-flex;align-items:center;justify-content:center;margin-right:10px;font-size:14px}
.gh .main{flex:1;display:flex;min-height:0}
.gh .nav{width:210px;border-right:1px solid #d0d7de;padding:10px 8px;font-size:16px;color:#1f2328}
.gh .nav div{padding:5px 10px;border-radius:6px}
.gh .nav .act{background:#0969da14;font-weight:700;border-left:3px solid #fd8c73}
.gh .ct{flex:1;padding:12px 18px;overflow:hidden}
.gh h3{margin:0 0 4px 0;font-size:23px}
.gh .box{border:1px solid #d0d7de;border-radius:6px;padding:10px 12px;margin:8px 0}
.gh .ya{font-family:'Geist Mono','DejaVu Sans Mono','Noto Sans Mono CJK JP',monospace;background:#f6f8fa;border:1px solid #d0d7de;border-radius:6px;padding:8px 10px;font-size:17px;line-height:1.45;white-space:pre}
.gh .btn{display:inline-block;background:#1f883d;color:#fff;border-radius:6px;padding:4px 12px;font-weight:700;font-size:15px}
.gh .radio{display:flex;gap:8px;align-items:flex-start;margin:6px 0}
.gh .dot{width:16px;height:16px;border-radius:50%;border:2px solid #8c959f;margin-top:4px;flex:none}
.gh .dot.on{border:5px solid #0969da}
.muted{color:#656d76}
/* flow helpers */
.flow{display:flex;flex-direction:column;align-items:stretch;gap:0;height:100%;justify-content:space-evenly;min-height:0}
.node{border-radius:10px;padding:5px 12px;text-align:center;font-weight:700;font-size:22px;border:2px solid transparent;line-height:1.3}
.arrow-d{align-self:center;width:0;height:0;border-left:9px solid transparent;border-right:9px solid transparent;border-top:11px solid #6b7280;margin:1px 0;flex:none}
.row{display:flex;gap:12px;align-items:stretch}
.row>*{flex:1}
.c-blue{background:#dbeafe;border-color:#60a5fa}.c-yellow{background:#fef3c7;border-color:#fbbf24}
.c-green{background:#dcfce7;border-color:#4ade80}.c-pink{background:#fce7f3;border-color:#f472b6}
.c-gray{background:#f1f5f9;border-color:#94a3b8}.c-red{background:#fee2e2;border-color:#f87171}
.c-purple{background:#ede9fe;border-color:#a78bfa}.c-orange{background:#ffedd5;border-color:#fb923c}
.small{font-size:18px;font-weight:400}
.xs{font-size:16px}
"""

ARROW_SVG = ""

def build_slide_html(meta, scene, idx, total, view, focus):
    ep = meta.get("episode", "")
    panels = []
    sides = ["L", "R"] if scene["split"] else ["L"]
    for sd in sides:
        pl = list(scene["panel"].get(sd) or ["図解", ""]) + ["", ""]; tag, lab = pl[0], pl[1]
        tag, lab = tag or "", lab or ""
        body = scene["html"].get(sd, "")
        vname = view.get(sd)
        if vname:
            m = re.search(r'<template data-variant="%s"[^>]*>(.*?)</template>' % re.escape(vname), body, flags=re.S)
            if not m: sys.exit(f"variant {vname} not found in scene '{scene['title']}' panel {sd}")
            body = m.group(1)
        # default variant: <template data-variant="x" data-default>
        if not vname:
            m = re.search(r'<template data-variant="[^"]*" data-default>(.*?)</template>', body, flags=re.S)
            if m: body = m.group(1)
        body = re.sub(r'<template data-variant="[^"]*"[^>]*>.*?</template>', "", body, flags=re.S)
        dark = 'dark' if 'data-dark' in body[:200] else ''
        foc = ' focus' if (focus == sd and scene["split"]) else ''
        here = '<div class="here">いまココ</div>' if foc else ''
        ph = f'<div class="ph"><span class="tag">{htmlmod.escape(tag)}</span><span class="lab">{lab}</span>{here}</div>' if (tag or lab) else ''
        panels.append(f'<div class="panel {dark}{foc}">{ph}<div class="pc">{body}</div></div>')
    return f"""<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="card"><div class="tbar">{f'<span class="ep">{htmlmod.escape(ep)}</span>' if ep else ''}<span class="tt">{scene['title']}</span><span class="pg">{idx} / {total}</span></div>
<div class="body">{''.join(panels)}</div></div></body></html>"""

def chrome_shot(html_path, png_path):
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", f"--window-size={W},{TOP_H}", f"--screenshot={png_path}",
                    "file://" + os.path.abspath(html_path)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# ---------------- bottom band (characters + subtitle) ----------------
_heads = {}
HEAD_H = 150
def head(kind, active):
    k = (kind, active)
    if k not in _heads:
        f = "metan_head.png" if kind == "めたん" else "zunda_head.png"
        im = Image.open(os.path.join(ROOT, "assets", f)).convert("RGBA")
        bb = im.getchannel("A").getbbox(); im = im.crop(bb)
        im = im.resize((round(im.width * HEAD_H / im.height), HEAD_H), Image.LANCZOS)
        if not active:
            rgb, a = im.convert("RGB"), im.getchannel("A")
            g = rgb.convert("L").convert("RGB")
            rgb = Image.blend(rgb, g, 0.35)
            rgb = Image.blend(rgb, Image.new("RGB", im.size, NAVY), 0.35)
            im = rgb.convert("RGBA"); im.putalpha(a)
        _heads[k] = im
    return _heads[k]

def wrap_plain(text, f, maxw):
    lines, cur = [], ""
    for ch in text:
        if ch == "\n":
            lines.append(cur); cur = ""; continue
        if f.getlength(cur + ch) > maxw and cur:
            # avoid starting a line with closing punctuation
            if ch in "、。」』）！？!?ー…" and len(cur) > 1:
                cur += ch; lines.append(cur); cur = ""; continue
            lines.append(cur); cur = ch
        else:
            cur += ch
    if cur or not lines: lines.append(cur)
    return lines

def bottom_band(spk, text):
    img = Image.new("RGB", (W, H - TOP_H + 12), NAVY)
    # characters
    for kind, cx in (("めたん", 92), ("ずんだもん", W - 92)):
        hd = head(kind, kind == spk)
        img.paste(hd, (int(cx - hd.width / 2), 4), hd)
    d = ImageDraw.Draw(img)
    for kind, cx in (("めたん", 92), ("ずんだもん", W - 92)):
        nm = SPEAKERS[kind]["name"]; f = font(19, True); tw = f.getlength(nm)
        col = SPEAKERS[kind]["color"] if kind == spk else (120, 120, 130)
        y0 = H - TOP_H - 34
        d.rounded_rectangle((cx - tw / 2 - 10, y0, cx + tw / 2 + 10, y0 + 30), 8, fill=col)
        d.text((cx, y0 + 15), nm, font=f, fill="white", anchor="mm")
    # subtitle box
    box = (186, 14, W - 186, H - TOP_H - 12)
    d.rounded_rectangle(box, 14, fill=(0, 0, 0), outline=SPEAKERS[spk]["color"], width=4)
    size = 34
    while True:
        f = font(size, True)
        ls = wrap_plain(text, f, box[2] - box[0] - 50)
        if len(ls) <= 2 or size <= 24: break
        size -= 2
    lh = int(size * 1.42)
    y = (box[1] + box[3]) / 2 - lh * len(ls) / 2
    for ln in ls:
        d.text(((box[0] + box[2]) / 2, y + lh / 2), ln, font=f, fill="white", anchor="mm")
        y += lh
    return img, len(ls)

def endcard():
    img = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(img)
    d.text((W / 2, 250), "ご視聴ありがとうございました", font=font(52, True), fill="white", anchor="mm")
    d.text((W / 2, 360), "GH-300（GitHub Copilot）学習ガイド 対話解説", font=font(28), fill=(207, 232, 216), anchor="mm")
    d.text((W / 2, 470), CREDIT, font=font(28, True), fill=(207, 232, 216), anchor="mm")
    for kind, cx in (("めたん", 330), ("ずんだもん", 950)):
        hd = head(kind, True)
        img.paste(hd, (int(cx - hd.width / 2), 530), hd)
    return img

# ---------------- main ----------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script"); ap.add_argument("out")
    ap.add_argument("--engine", default="http://127.0.0.1:50021")
    ap.add_argument("--work", default=None)
    ap.add_argument("--slides-only", action="store_true")
    ap.add_argument("--no-endcard", action="store_true")
    a = ap.parse_args()
    work = os.path.abspath(a.work or os.path.join(ROOT, "work", os.path.splitext(os.path.basename(a.script))[0]))
    for sub in ("wav", "slides", "frames", "html"):
        os.makedirs(os.path.join(work, sub), exist_ok=True)
    meta, scenes = parse(a.script)

    # expand timeline (visual states per line)
    tl = []
    for si, sc in enumerate(scenes, 1):
        view = {}; focus_default = "B"
        for item in sc["lines"]:
            if item[0] == "view":
                view[item[1]] = item[2]; continue
            _, side, spk, text = item
            tl.append(dict(scene=si, side=side, speaker=spk, text=text, view=dict(view)))
    # unique slide images
    jobs = {}
    for e in tl:
        key = (e["scene"], json.dumps(e["view"], sort_keys=True), e["side"])
        e["skey"] = key
        jobs.setdefault(key, None)
    def render_slide(key):
        si, vj, side = key
        hp = os.path.join(work, "html", hashlib.sha1(repr(key).encode()).hexdigest()[:12] + ".html")
        pp = hp[:-5] + ".png"
        open(hp, "w", encoding="utf-8").write(build_slide_html(meta, scenes[si - 1], si, len(scenes), json.loads(vj), side))
        chrome_shot(hp, pp)
        return key, pp
    with ThreadPoolExecutor(4) as ex:
        for key, pp in ex.map(render_slide, list(jobs)):
            jobs[key] = pp
    if a.slides_only:
        for k, v in jobs.items(): print(k[0], k[2], v)
        return

    # audio + frames
    concat, pcm, t = [], bytearray(), 0.0
    sr = nch = swid = None
    timeline = []
    n = 0
    scene_lines = {}
    for e in tl: scene_lines.setdefault(e["scene"], []).append(e)
    for e in tl:
        n += 1
        wp = tts(a.engine, yomi(e["text"]), e["speaker"], os.path.join(work, "wav"))
        dur, rate, ch, sw = wav_info(wp)
        if sr is None: sr, nch, swid = rate, ch, sw
        last = scene_lines[e["scene"]][-1] is e
        gap = GAP + (SCENE_GAP if last else 0)
        with wave.open(wp) as w: pcm += w.readframes(w.getnframes())
        pcm += b"\x00" * int(gap * sr) * nch * swid
        slide = Image.open(jobs[e["skey"]]).convert("RGB")
        band, nlines = bottom_band(e["speaker"], disp(e["text"]))
        if nlines > 2: print("WARN subtitle >2 lines:", e["text"])
        fr = Image.new("RGB", (W, H), NAVY)
        fr.paste(slide.resize((W, TOP_H)) if slide.size != (W, TOP_H) else slide, (0, 0))
        fr.paste(band, (0, TOP_H))
        fp = os.path.join(work, "frames", f"{n:04d}.png"); fr.save(fp)
        total = dur + gap
        concat.append(f"file '{fp}'\nduration {total:.4f}\n")
        timeline.append(dict(n=n, scene=e["scene"], title=scenes[e["scene"] - 1]["title"], speaker=e["speaker"],
                             start=round(t, 2), dur=round(total, 2), text=disp(e["text"])))
        t += total
        print(f"[{n:03d}] {t:7.2f}s {e['speaker']}: {disp(e['text'])[:40]}", flush=True)
    if not a.no_endcard:
        ef = os.path.join(work, "frames", "end.png"); endcard().save(ef)
        concat.append(f"file '{ef}'\nduration {ENDCARD_SEC}\n"); fp = ef; t += ENDCARD_SEC
        pcm += b"\x00" * int(ENDCARD_SEC * sr) * nch * swid
    concat.append(f"file '{fp}'\n")
    open(os.path.join(work, "frames.txt"), "w").write("".join(concat))
    with wave.open(os.path.join(work, "audio.wav"), "wb") as w:
        w.setnchannels(nch); w.setsampwidth(swid); w.setframerate(sr); w.writeframes(bytes(pcm))
    json.dump(timeline, open(os.path.join(work, "timeline.json"), "w"), ensure_ascii=False, indent=1)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(work, "frames.txt"),
                    "-i", os.path.join(work, "audio.wav"), "-vf", "fps=10,format=yuv420p",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "26", "-tune", "stillimage",
                    "-c:a", "aac", "-b:a", "80k", "-ac", "1", "-ar", "44100", "-shortest", "-movflags", "+faststart", a.out], check=True)
    print("done:", a.out, f"{t:.1f}s", f"{os.path.getsize(a.out)/1e6:.1f}MB")

if __name__ == "__main__":
    main()
