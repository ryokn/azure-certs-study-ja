#!/usr/bin/env python3
"""共通ツール: 練習問題（10問×5セット）HTML の画面（CSS / JS）・データ検証・生成 HTML の検証。

gh-300 / dp-750 / sc-500 の各 `scripts/build_mock_exam.py` から読み込んで使う（標準ライブラリのみ。
JS の構文チェックとスモークテストには node が必要）。

- 画面: CSS は tools/mock_exam.css（学習ガイドのデザイン案 A に合わせた配色・書体）、JS は本ファイル内
- 直接実行すると GH-300 の練習問題を生成・検証する（gh-300/scripts/build_mock_exam.py と同じ動作）
"""
from __future__ import annotations

import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
ROOT = REPO / "gh-300"
DATA = ROOT / "scripts" / "mock_exam_data.json"
OUT = ROOT / "gh-300-mock-exam.html"
STORAGE_KEY = "gh300_mock_exam_v1"
LETTERS = "ABCDE"
MAX_LEN_DIFF = 30  # 設問内の選択肢の最大文字数差（目安・自然な日本語を優先した緩めの基準）

results: list[tuple[bool, str, str]] = []


def check(ok: bool, name: str, detail: str = "") -> None:
    results.append((bool(ok), name, detail))


def plain_len(s: str) -> int:
    """表示上の長さ（Markdown 記号を除いた文字数）。"""
    return len(re.sub(r"[`*]", "", s))


def md_inline(s: str) -> str:
    """`code` と **bold** だけを扱う最小のインライン変換（先に HTML エスケープ）。"""
    s = html.escape(s, quote=False)
    codes: list[str] = []

    def stash(m: re.Match) -> str:
        codes.append(m.group(1))
        return f"\x00{len(codes) - 1}\x00"

    s = re.sub(r"`([^`]+)`", stash, s)  # コード内の ** を太字と誤認しないよう先に退避
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{codes[int(m.group(1))]}</code>", s)


# ---------------------------------------------------------------- data checks
def validate_data(d: dict) -> None:
    qs = d["questions"]
    doms = d["meta"]["domains"]
    check(len(qs) == 50, "総問題数 = 50", f"{len(qs)} 問")

    by_set = defaultdict(list)
    for q in qs:
        by_set[q["set"]].append(q)
    check(sorted(by_set) == [1, 2, 3, 4, 5], "セット番号 1〜5", str(sorted(by_set)))
    check(all(len(v) == 10 for v in by_set.values()), "各セット 10 問",
          ", ".join(f"Set{k}={len(v)}" for k, v in sorted(by_set.items())))
    for k, v in by_set.items():
        nos = sorted(q["no"] for q in v)
        check(nos == list(range(1, 11)), f"Set{k} の問番号が 1〜10", str(nos))

    multi = [q for q in qs if q["type"] == "multi"]
    check(16 <= len(multi) <= 17, "複数選択 16〜17 問", f"{len(multi)} 問")
    per_set_multi = {k: sum(q["type"] == "multi" for q in v) for k, v in by_set.items()}
    check(all(3 <= n <= 4 for n in per_set_multi.values()), "複数選択 各セット 3〜4 問",
          ", ".join(f"Set{k}={n}" for k, n in sorted(per_set_multi.items())))

    # 必須フィールド
    missing = []
    for q in qs:
        qid = f"S{q['set']}-Q{q['no']}"
        if q.get("domain") not in doms:
            missing.append(f"{qid}:domain")
        if not q.get("explanation", "").strip():
            missing.append(f"{qid}:explanation")
        if not q.get("stem", "").strip():
            missing.append(f"{qid}:stem")
        if any(not o.get("why", "").strip() for o in q["options"]):
            missing.append(f"{qid}:option.why")
        if q["type"] not in ("single", "multi"):
            missing.append(f"{qid}:type")
    check(not missing, "全問に解説・ドメイン・セット番号・選択肢別解説", ", ".join(missing) or "OK")

    # ドメイン分布（各セットで 4 ドメイン以上、全体は配点比におおむね比例）
    dom_total = Counter(q["domain"] for q in qs)
    for k, v in sorted(by_set.items()):
        cnt = Counter(q["domain"] for q in v)
        check(len(cnt) >= 5, f"Set{k} が 5 ドメイン以上を横断", dict(sorted(cnt.items())))
    expected = {"D1": (12, 16), "D2": (7, 10), "D3": (5, 8), "D4": (5, 8), "D5": (5, 8), "D6": (5, 8)}
    bad = {k: dom_total[k] for k, (lo, hi) in expected.items() if not lo <= dom_total[k] <= hi}
    check(not bad, "全体のドメイン配分が公式配点比におおむね比例", dict(sorted(dom_total.items())))

    # 選択肢・正解の形式
    struct_err, stem_err = [], []
    for q in qs:
        qid = f"S{q['set']}-Q{q['no']}"
        n = len(q["options"])
        letters = LETTERS[:n]
        ans = q["answer"]
        if n not in (4, 5) or any(a not in letters for a in ans) or len(set(ans)) != len(ans):
            struct_err.append(qid)
        if q["type"] == "single" and len(ans) != 1:
            struct_err.append(qid + "(single)")
        if q["type"] == "multi":
            if q.get("pick") != len(ans) or len(ans) < 2:
                struct_err.append(qid + "(pick)")
            if f"{q.get('pick')}つ選べ" not in q["stem"]:
                stem_err.append(qid)
    check(not struct_err, "選択肢数（4〜5）と正解記号の整合", ", ".join(struct_err) or "OK")
    check(not stem_err, "複数選択の設問末尾に「Nつ選べ」を明記", ", ".join(stem_err) or "OK")

    # 長さバランス
    single_err, multi_err, diff_err = [], [], []
    max_diff_seen = 0
    for q in qs:
        qid = f"S{q['set']}-Q{q['no']}"
        lens = [plain_len(o["text"]) for o in q["options"]]
        idx = [LETTERS.index(a) for a in q["answer"]]
        diff = max(lens) - min(lens)
        max_diff_seen = max(max_diff_seen, diff)
        if diff > MAX_LEN_DIFF:
            diff_err.append(f"{qid}({diff})")
        if q["type"] == "single":
            c = lens[idx[0]]
            others = [l for i, l in enumerate(lens) if i != idx[0]]
            if c > max(others):
                single_err.append(f"{qid}:単独最長")
            if c < min(others):
                single_err.append(f"{qid}:単独最短")
        else:
            corr = [lens[i] for i in idx]
            wrong = [l for i, l in enumerate(lens) if i not in idx]
            if min(corr) > max(wrong):
                multi_err.append(qid)
    check(not single_err, "単一選択: 正解が単独最長／単独最短でない", ", ".join(single_err) or "OK")
    check(not multi_err, "複数選択: 正解群がすべての不正解より厳密に長くない", ", ".join(multi_err) or "OK")
    check(not diff_err, f"設問内の選択肢長差 ≤ {MAX_LEN_DIFF} 字", ", ".join(diff_err) or f"最大 {max_diff_seen} 字")

    # 正解記号の分布
    singles = [q for q in qs if q["type"] == "single"]
    sc = Counter(q["answer"][0] for q in singles)
    share = {k: sc.get(k, 0) / len(singles) for k in "ABCD"}
    check(all(0.18 <= v <= 0.32 for v in share.values()),
          "単一選択の正解記号 A〜D が均等（各 18〜32%）",
          ", ".join(f"{k}={sc.get(k, 0)}" for k in "ABCD"))
    allc = Counter(a for q in qs for a in q["answer"])
    multi_c = Counter(a for q in multi for a in q["answer"])
    check(all(multi_c.get(k, 0) >= 4 for k in LETTERS), "複数選択の正解記号 A〜E がすべて出現（各 4 回以上）",
          ", ".join(f"{k}={multi_c.get(k, 0)}" for k in LETTERS))
    run_err = []
    for k, v in sorted(by_set.items()):
        seq = [q["answer"][0] for q in sorted(v, key=lambda x: x["no"]) if q["type"] == "single"]
        for i in range(len(seq) - 2):
            if seq[i] == seq[i + 1] == seq[i + 2]:
                run_err.append(f"Set{k}:{seq[i]}")
        # 連続する設問（単一）として隣接 3 問も確認
        ordered = sorted(v, key=lambda x: x["no"])
        for i in range(len(ordered) - 2):
            trio = ordered[i:i + 3]
            if all(t["type"] == "single" for t in trio) and len({t["answer"][0] for t in trio}) == 1:
                run_err.append(f"Set{k}:Q{trio[0]['no']}-")
    check(not run_err, "同一セット内で単一選択の同じ正解記号が 3 連続しない", ", ".join(run_err) or "OK")

    # 個人情報・スコア等の混入防止（簡易）
    blob = json.dumps(d, ensure_ascii=False)
    pii = [w for w in ("857", "受験日", "合格しました", "ryokn") if w in blob]
    check(not pii, "個人のスコア・日程などを含まない", ", ".join(pii) or "OK")

    print("\n[内訳]")
    for k, v in sorted(by_set.items()):
        cnt = Counter(q["domain"] for q in v)
        m = sum(q["type"] == "multi" for q in v)
        print(f"  Set{k}: 単一 {10 - m} / 複数 {m} | " + " ".join(f"{dk}={cnt.get(dk, 0)}" for dk in doms))
    print("  全体ドメイン: " + " ".join(f"{dk}={dom_total.get(dk, 0)}" for dk in doms))
    print(f"  単一選択 {len(singles)} 問 / 複数選択 {len(multi)} 問")
    print("  単一正解記号: " + " ".join(f"{k}={sc.get(k, 0)}" for k in "ABCD")
          + " | 全正解記号: " + " ".join(f"{k}={allc.get(k, 0)}" for k in LETTERS))
    topics = Counter(q["topic"].split("（")[0] for q in qs if "CLI" in q["topic"])
    print(f"  CLI 関連の設問: {sum(topics.values())} 問")


# --------------------------------------------------------------- HTML render
def build_payload(d: dict) -> dict:
    qs = []
    for q in sorted(d["questions"], key=lambda x: (x["set"], x["no"])):
        qs.append({
            "id": f"S{q['set']}-Q{q['no']}",
            "set": q["set"], "no": q["no"], "domain": q["domain"],
            "type": q["type"], "pick": q.get("pick", 1), "topic": q.get("topic", ""),
            "stem": md_inline(q["stem"]),
            "options": [{"t": md_inline(o["text"]), "w": md_inline(o["why"])} for o in q["options"]],
            "answer": q["answer"],
            "exp": md_inline(q["explanation"]),
            "refs": md_inline(q.get("refs", "")),
        })
    return {"meta": d["meta"], "questions": qs, "storageKey": STORAGE_KEY}


CSS = (Path(__file__).resolve().parent / "mock_exam.css").read_text(encoding="utf-8")

JS = r"""
(function(){
'use strict';
var DATA = JSON.parse(document.getElementById('exam-data').textContent);
var Q = DATA.questions, META = DATA.meta, KEY = DATA.storageKey, L = 'ABCDE';
var DOMS = Object.keys(META.domains);
var state = load();
function load(){
  try{var s=JSON.parse(localStorage.getItem(KEY)||'null');if(s&&s.answers&&s.checked)return s;}catch(e){}
  return {answers:{},checked:{},view:'1',wrongOnly:false};
}
function save(){try{localStorage.setItem(KEY,JSON.stringify(state));}catch(e){}}
function bySet(n){return Q.filter(function(q){return q.set===n;});}
function inView(){
  if(state.view==='all'||state.view==='result')return Q;
  return bySet(Number(state.view));
}
function sel(q){return (state.answers[q.id]||[]).slice().sort();}
function isCorrect(q){var a=sel(q),b=q.answer.slice().sort();return a.length===b.length&&a.every(function(x,i){return x===b[i];});}
function stats(list){
  var done=0,ok=0;list.forEach(function(q){if(state.checked[q.id]){done++;if(isCorrect(q))ok++;}});
  return {total:list.length,done:done,ok:ok};
}
function pct(a,b){return b?Math.round(a*1000/b)/10:0;}
function el(tag,cls,html){var e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;return e;}

function renderTabs(){
  var nav=document.getElementById('tabs');nav.innerHTML='';
  var items=[['1','Set 1'],['2','Set 2'],['3','Set 3'],['4','Set 4'],['5','Set 5'],['all','全50問'],['result','成績']];
  items.forEach(function(it){
    var b=el('button',state.view===it[0]?'on':'');b.type='button';
    var list=(it[0]==='all'||it[0]==='result')?Q:bySet(Number(it[0]));var s=stats(list);
    b.innerHTML=it[1]+(it[0]==='result'?'':'<span class="pg">'+s.done+'/'+s.total+'</span>');
    b.addEventListener('click',function(){state.view=it[0];save();render();window.scrollTo(0,0);});
    nav.appendChild(b);
  });
}

function verdict(s){
  if(s.done<s.total)return '<span class="verdict na">採点済み '+s.done+'/'+s.total+'（全問採点で判定）</span>';
  return pct(s.ok,s.total)>=70?'<span class="verdict pass">合格ライン到達（70%以上）</span>':'<span class="verdict fail">合格ライン未達（70%未満）</span>';
}
function domainBars(list){
  var h='';
  DOMS.forEach(function(d){
    var ql=list.filter(function(q){return q.domain===d;});if(!ql.length)return;
    var s=stats(ql);var p=s.done?pct(s.ok,s.done):0;
    var cls=!s.done?'':(p>=70?'hi':(p>=50?'mid':'low'));
    h+='<div class="dbar"><div>'+d+' '+META.domains[d].name+' <span class="hint">('+META.domains[d].weight+')</span></div>'+
       '<div class="track"><div class="fill '+cls+'" style="width:'+(s.done?p:0)+'%"></div></div>'+
       '<div class="num">'+s.ok+'/'+s.done+(s.done?' ('+p+'%)':'')+'</div></div>';
  });
  return h+'<div class="hint">バーは「採点済みの問題」に対する正答率。破線は 70% の目安線（公式の合格点は 1,000 点中 700 点のスケールスコア）。</div>';
}
function scorePanel(list,title){
  var s=stats(list);
  var p=el('div','panel');
  p.innerHTML='<h2>'+title+'</h2><div class="score"><span class="big">'+s.ok+' / '+s.total+'</span>'+
   '<span>正答率 '+pct(s.ok,s.total)+'%（採点済み '+s.done+' 問中 '+s.ok+' 問正解）</span>'+verdict(s)+'</div>'+domainBars(list);
  return p;
}

function renderResult(main){
  main.appendChild(scorePanel(Q,'全体の成績（50問）'));
  var p=el('div','panel');var h='<h2>セット別</h2><table class="st"><tr><th>セット</th><th>採点済み</th><th>正解</th><th>正答率（10問中）</th><th>判定</th></tr>';
  for(var n=1;n<=5;n++){var s=stats(bySet(n));h+='<tr><td>Set '+n+'</td><td>'+s.done+'/10</td><td>'+s.ok+'</td><td>'+pct(s.ok,10)+'%</td><td>'+verdict(s)+'</td></tr>';}
  p.innerHTML=h+'</table>';main.appendChild(p);
  var t=el('div','panel');var types={single:[],multi:[]};Q.forEach(function(q){types[q.type].push(q);});
  var a=stats(types.single),b=stats(types.multi);
  t.innerHTML='<h2>形式別</h2><div>単一選択: '+a.ok+'/'+a.done+'（採点済み） ／ 複数選択: '+b.ok+'/'+b.done+'（採点済み）</div><div class="hint">複数選択は指定数を過不足なく選び、すべて一致した場合のみ正解として扱います。</div>';
  main.appendChild(t);
  var r=el('div','bar');var rb=el('button','btn ng','全セットの解答をリセット');rb.type='button';
  rb.addEventListener('click',function(){if(confirm('全50問の解答と採点結果を消去します。よろしいですか？')){state.answers={};state.checked={};save();render();}});
  r.appendChild(rb);main.appendChild(r);
}

function toolbar(main,list,label){
  var bar=el('div','bar');
  var g=el('button','btn','まとめて採点');g.type='button';
  g.addEventListener('click',function(){
    var un=list.filter(function(q){return !state.checked[q.id]&&!(state.answers[q.id]||[]).length;}).length;
    if(un&&!confirm('未回答が '+un+' 問あります。未回答は不正解として採点します。よろしいですか？'))return;
    list.forEach(function(q){state.checked[q.id]=true;});save();render();
  });
  var r=el('button','btn sub',label+'をリセット');r.type='button';
  r.addEventListener('click',function(){if(!confirm(label+'の解答と採点結果を消去します。よろしいですか？'))return;
    list.forEach(function(q){delete state.answers[q.id];delete state.checked[q.id];});save();render();});
  var tg=el('label','tg');var cb=document.createElement('input');cb.type='checkbox';cb.checked=!!state.wrongOnly;
  cb.addEventListener('change',function(){state.wrongOnly=cb.checked;save();render();});
  tg.appendChild(cb);tg.appendChild(document.createTextNode('間違えた問題だけ表示'));
  bar.appendChild(g);bar.appendChild(r);bar.appendChild(tg);main.appendChild(bar);
}

function card(q){
  var checked=!!state.checked[q.id],ok=checked&&isCorrect(q),mine=state.answers[q.id]||[];
  var c=el('div','q'+(checked?(ok?' ok':' ng'):''));c.id=q.id;
  var dm=META.domains[q.domain];
  var head='<span class="qn">Set '+q.set+' – Q'+q.no+'</span>'+
    '<span class="bd dom" title="'+dm.en+'">'+q.domain+' '+dm.name+'</span>'+
    (q.type==='multi'?'<span class="bd multi">複数選択（'+q.pick+'つ選択）</span>':'<span class="bd single">単一選択</span>')+
    (q.topic?'<span class="bd topic">'+q.topic+'</span>':'')+
    (checked?(ok?'<span class="bd res-ok">○ 正解</span>':'<span class="bd res-ng">× 不正解</span>'):'');
  c.appendChild(el('div','qh',head));
  c.appendChild(el('div','stem',q.stem));
  var name='n_'+q.id;
  q.options.forEach(function(o,i){
    var lt=L[i],isAns=q.answer.indexOf(lt)>=0,picked=mine.indexOf(lt)>=0;
    var cls='opt'+(picked?' sel':'')+(checked?(' locked'+(isAns?' c':(picked?' x':''))):'');
    var lab=el('label',cls);
    var inp=document.createElement('input');inp.type=q.type==='multi'?'checkbox':'radio';inp.name=name;inp.value=lt;inp.checked=picked;inp.disabled=checked;
    inp.addEventListener('change',function(){
      var cur=(state.answers[q.id]||[]).slice();
      if(q.type==='multi'){var k=cur.indexOf(lt);if(inp.checked&&k<0)cur.push(lt);if(!inp.checked&&k>=0)cur.splice(k,1);}
      else cur=[lt];
      state.answers[q.id]=cur;save();render(true);
    });
    lab.appendChild(inp);lab.appendChild(el('span','lt',lt+'.'));lab.appendChild(el('span','',o.t));c.appendChild(lab);
  });
  var qa=el('div','qa');
  if(!checked){
    var b=el('button','btn','答え合わせ');b.type='button';
    var need=q.type==='multi'?q.pick:1;b.disabled=mine.length===0;
    b.addEventListener('click',function(){state.checked[q.id]=true;save();render(true);});
    qa.appendChild(b);
    qa.appendChild(el('span','hint',q.type==='multi'?('選択中 '+mine.length+' / '+need):''));
  }else{
    var u=el('button','btn sub','この問題をやり直す');u.type='button';
    u.addEventListener('click',function(){delete state.checked[q.id];delete state.answers[q.id];save();render(true);});
    qa.appendChild(u);
  }
  c.appendChild(qa);
  if(checked){
    var h='<div class="ans">正解: '+q.answer.join(', ')+'　／　あなたの解答: '+(mine.length?mine.slice().sort().join(', '):'（未回答）')+'</div>';
    h+='<div>'+q.exp+'</div><ul>';
    q.options.forEach(function(o,i){var lt=L[i],isAns=q.answer.indexOf(lt)>=0;h+='<li class="'+(isAns?'c':'x')+'"><strong>'+lt+'</strong>: '+o.w+'</li>';});
    h+='</ul>'+(q.refs?'<div class="ref">根拠: '+q.refs+'</div>':'');
    c.appendChild(el('div','exp',h));
  }
  return c;
}

function render(keepScroll){
  var y=window.scrollY;
  renderTabs();
  var main=document.getElementById('main');main.innerHTML='';
  if(state.view==='result'){renderResult(main);}
  else{
    var list=inView(),label=state.view==='all'?'全50問':'Set '+state.view;
    main.appendChild(scorePanel(list,label+' のスコア'));
    toolbar(main,list,label);
    var shown=list.filter(function(q){return !state.wrongOnly||(state.checked[q.id]&&!isCorrect(q));});
    if(!shown.length)main.appendChild(el('div','empty panel',state.wrongOnly?'間違えた問題はありません（未採点の問題は表示されません）。':'問題がありません。'));
    var cur=0;
    shown.forEach(function(q){
      if(state.view==='all'&&q.set!==cur){cur=q.set;main.appendChild(el('h2','sethead','Set '+cur));}
      main.appendChild(card(q));
    });
  }
  if(keepScroll)window.scrollTo(0,y);
}
render();
})();
"""


def check_markup(pl: dict) -> None:
    """生成済みテキストに Markdown 記号（** や `）が取り残されていないか。"""
    bad = []
    for q in pl["questions"]:
        parts = [q["stem"], q["exp"]] + [o["t"] for o in q["options"]] + [o["w"] for o in q["options"]]
        for s in parts:
            if re.search(r"\*\*|`", re.sub(r"<code>.*?</code>", "", s)):
                bad.append(q["id"])
                break
    check(not bad, "Markdown 記号の取り残しがない（コード内の ** を太字と誤認しない）", ", ".join(bad) or "OK")


def build_html(d: dict) -> str:
    pl = build_payload(d)
    check_markup(pl)
    payload = json.dumps(pl, ensure_ascii=False).replace("</", "<\\/")
    meta = d["meta"]
    dom_rows = " ／ ".join(f"{k} {v['name']} {v['weight']}" for k, v in meta["domains"].items())
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(meta['title'])}</title>
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<header class="hero">
<h1>{html.escape(meta['title'])}</h1>
<p>公式プラクティスより難しめの本番相当レベル。各セット 10 問（単一選択＋複数選択 3〜4 問）で、6 ドメインを横断するミニ模試として使えます。</p>
<p>使い方: 選択 →「答え合わせ」で解説表示。セット単位の「まとめて採点」も可。解答はこのブラウザ（localStorage）に保存されます。</p>
<p class="src">出題範囲: {html.escape(dom_rows)}<br>根拠: {html.escape(meta['basis'])}。{html.escape(meta['note'])}</p>
</header>
<nav class="tabs" id="tabs" aria-label="セット切替"></nav>
<main id="main"></main>
<footer>GH-300 本番水準 練習問題 {html.escape(meta['version'])}（オリジナル問題）。保存キー: <code>{STORAGE_KEY}</code>。生成: scripts/build_mock_exam.py ← scripts/mock_exam_data.json（HTML は直接編集しない）。</footer>
</div>
<script type="application/json" id="exam-data">{payload}</script>
<script>{JS}</script>
</body>
</html>
"""


# --------------------------------------------------------------- HTML checks
class TagChecker(HTMLParser):
    VOID = {"meta", "br", "input", "img", "link", "hr", "source", "wbr"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.errors: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"</{tag}> 不一致（直前: {self.stack[-1] if self.stack else 'なし'}）")
            if tag in self.stack:
                while self.stack and self.stack.pop() != tag:
                    pass
        else:
            self.stack.pop()


def validate_html(text: str) -> None:
    tc = TagChecker()
    tc.feed(text)
    tc.close()
    check(not tc.errors and not tc.stack, "HTML タグの対応（構文）",
          "; ".join(tc.errors[:5]) or (f"未閉鎖: {tc.stack}" if tc.stack else "OK"))
    ext = re.findall(r"""(?:src|href)\s*=\s*["']?(?:https?:)?//|@import|url\(\s*["']?(?:https?:)?//""", text, re.I)
    check(not ext, "外部リソース（CDN・外部フォント・外部スクリプト）に依存しない", f"{len(ext)} 件" if ext else "OK")
    check(STORAGE_KEY in text, f"localStorage キー {STORAGE_KEY} を使用")
    check('name="viewport"' in text, "モバイル用 viewport を指定")

    m = re.search(r'<script type="application/json" id="exam-data">(.*?)</script>', text, re.S)
    try:
        data = json.loads(m.group(1).replace("<\\/", "</")) if m else None
        ok = data is not None and len(data["questions"]) == 50
    except Exception as e:  # noqa: BLE001
        ok, data = False, str(e)
    check(ok, "埋め込み JSON データが解析可能で 50 問")

    scripts = re.findall(r"<script>(.*?)</script>", text, re.S)
    node = shutil.which("node")
    if not node:
        check(False, "埋め込み JS の構文チェック（node --check）", "node が見つからない")
        return
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "exam.js"
        p.write_text("\n".join(scripts), encoding="utf-8")
        r = subprocess.run([node, "--check", str(p)], capture_output=True, text=True)
        check(r.returncode == 0, "埋め込み JS の構文チェック（node --check）", r.stderr.strip()[:300] or "OK")
        # 簡易スモークテスト: DOM と localStorage をスタブして描画・採点ロジックを実行
        dpath = Path(td) / "data.json"
        dpath.write_text(m.group(1) if m else "", encoding="utf-8")
        smoke = Path(td) / "smoke.js"
        smoke.write_text(SMOKE.replace("__DATA__", json.dumps(str(dpath))) + "\n" + "\n".join(scripts) + "\n"
                         + SMOKE_POST.replace("__DATA__", json.dumps(str(dpath))),
                         encoding="utf-8")
        r2 = subprocess.run([node, str(smoke)], capture_output=True, text=True, timeout=60)
        check(r2.returncode == 0 and "SMOKE_OK" in r2.stdout, "JS スモークテスト（描画・保存の実行）",
              (r2.stdout + r2.stderr).strip()[:600] or "OK")


SMOKE = r"""
// 最小 DOM スタブ（描画が例外なく完走し、localStorage に保存されることを確認）
function Node(tag){this.tagName=tag;this.children=[];this.className='';this._h='';this.style={};this.listeners={};}
Object.defineProperty(Node.prototype,'innerHTML',{get:function(){return this._h;},set:function(v){this._h=v;this.children=[];}});
Node.prototype.appendChild=function(c){this.children.push(c);return c;};
Node.prototype.addEventListener=function(t,f){this.listeners[t]=f;};
var nodes={};
var store={};
global.localStorage={getItem:function(k){return store[k]||null;},setItem:function(k,v){store[k]=String(v);}};
global.window={scrollY:0,scrollTo:function(){}};
global.confirm=function(){return true;};
global.document={
  getElementById:function(id){
    if(id==='exam-data'){return {textContent:require('fs').readFileSync(__DATA__,'utf8')};}
    return nodes[id]||(nodes[id]=new Node('div'));
  },
  createElement:function(t){return new Node(t);},
  createTextNode:function(t){return {text:t};}
};
"""


SMOKE_POST = r"""
function all(n,acc){acc=acc||[];if(!n)return acc;acc.push(n);(n.children||[]).forEach(function(c){all(c,acc);});return acc;}
function cards(){return all(nodes.main).filter(function(n){return /^q( |$)/.test(n.className||'');});}
function fail(m){console.error(m);process.exit(1);}
var D=JSON.parse(require('fs').readFileSync(__DATA__,'utf8'));var q1=D.questions[0];
if(cards().length!==10)fail('expected 10 cards, got '+cards().length);
// 1 問目: 正解を選ぶ → 答え合わせ
var inp=all(cards()[0]).filter(function(n){return n.tagName==='input'&&n.value===q1.answer[0];})[0];
inp.checked=true;inp.listeners.change();
var btn=all(cards()[0]).filter(function(n){return n.tagName==='button'&&n.innerHTML==='答え合わせ';})[0];
if(!btn||btn.disabled)fail('check button missing/disabled');btn.listeners.click();
var s=JSON.parse(store['gh300_mock_exam_v1']||'null');
if(!s||!s.checked[q1.id]||s.answers[q1.id][0]!==q1.answer[0])fail('state not saved after check');
if(!/ ok/.test(cards()[0].className))fail('first card not marked correct');
// まとめて採点（未回答は不正解）→ 間違えた問題だけ表示で 9 問
var g=all(nodes.main).filter(function(n){return n.tagName==='button'&&n.innerHTML==='まとめて採点';})[0];g.listeners.click();
var cb=all(nodes.main).filter(function(n){return n.tagName==='input'&&n.type==='checkbox'&&!n.name;})[0];cb.checked=true;cb.listeners.change();
if(cards().length!==9)fail('wrong-only filter expected 9, got '+cards().length);
// 成績タブ・全50問タブが描画できる
var tabs=nodes.tabs.children;tabs[6].listeners.click();tabs=nodes.tabs.children;tabs[5].listeners.click();
cb=all(nodes.main).filter(function(n){return n.tagName==='input'&&n.type==='checkbox'&&!n.name;})[0];cb.checked=false;cb.listeners.change();
if(cards().length!==50)fail('all view expected 50, got '+cards().length);
console.log('SMOKE_OK');
"""


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    validate_data(d)
    text = build_html(d)
    OUT.write_text(text, encoding="utf-8")
    validate_html(text)
    print("\n[自動検証]")
    fails = 0
    for ok, name, detail in results:
        fails += not ok
        print(f"  {'PASS' if ok else 'FAIL'}  {name}" + (f" — {detail}" if detail else ""))
    print(f"\n出力: {OUT.relative_to(ROOT)}（{OUT.stat().st_size:,} bytes）  結果: {len(results) - fails} PASS / {fails} FAIL")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
