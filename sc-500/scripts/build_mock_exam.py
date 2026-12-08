#!/usr/bin/env python3
"""SC-500 本番水準 練習問題（10問×5セット）HTML 生成＋自動品質検証。

使い方:  python3 sc-500/scripts/build_mock_exam.py
入力:    sc-500/scripts/mock_exam_data.json（正本データ）
出力:    sc-500/sc-500-mock-exam.html（単一ファイル・外部依存なし）
検証に 1 つでも FAIL があれば終了コード 1。node が必要（JS の構文チェックとスモークテスト）。

画面（CSS / JS）、HTML の検証、データ検証の補助は gh-300/scripts/build_mock_exam.py を再利用し、
ここでは SC-500 の合格基準（構成・配点比・選択肢のバランス）と差し替え箇所だけを持つ。
"""
from __future__ import annotations

import html
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "scripts" / "mock_exam_data.json"
OUT = ROOT / "sc-500-mock-exam.html"
STORAGE_KEY = "sc500_mock_exam_v1"
LETTERS = "ABCDE"
MAX_LEN_DIFF = 30  # 設問内の選択肢の最大文字数差
SETS, PER_SET = 5, 10
# 公式配点（%）。各セットと全体の問題数がこの範囲に収まること
WEIGHTS = {"D1": (20, 25), "D2": (25, 30), "D3": (20, 25), "D4": (20, 25)}

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("gh300_mock", ROOT.parent / "gh-300" / "scripts" / "build_mock_exam.py")
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)
base.STORAGE_KEY = STORAGE_KEY
check = base.check


def replace_once(text: str, old: str, new: str) -> str:
    assert old in text, f"gh-300 側のテンプレートが変わった: {old!r}"
    return text.replace(old, new)


base.SMOKE_POST = replace_once(base.SMOKE_POST, "gh300_mock_exam_v1", STORAGE_KEY)
# 1 問目が複数選択でも通るよう、正解をすべて選ぶ（再描画されるので都度 input を取り直す）
base.SMOKE_POST = replace_once(
    base.SMOKE_POST,
    "var inp=all(cards()[0]).filter(function(n){return n.tagName==='input'&&n.value===q1.answer[0];})[0];\n"
    "inp.checked=true;inp.listeners.change();",
    "q1.answer.forEach(function(a){var inp=all(cards()[0]).filter(function(n){return n.tagName==='input'&&n.value===a;})[0];"
    "inp.checked=true;inp.listeners.change();});")


def validate_data(d: dict) -> None:
    qs, doms = d["questions"], d["meta"]["domains"]
    total = SETS * PER_SET
    check(len(qs) == total, f"総問題数 = {total}", f"{len(qs)} 問")
    check(sorted(doms) == sorted(WEIGHTS), "ドメイン定義が公式の 4 領域", ", ".join(doms))

    by_set = defaultdict(list)
    for q in qs:
        by_set[q["set"]].append(q)
    check(sorted(by_set) == list(range(1, SETS + 1)), "セット番号 1〜5", str(sorted(by_set)))
    check(all(sorted(q["no"] for q in v) == list(range(1, PER_SET + 1)) for v in by_set.values()), "各セットの問番号が 1〜10")

    # 必須項目・構造（以降の検証はこれが通ることを前提にする）
    errors = []
    for q in qs:
        qid = f"S{q.get('set')}-Q{q.get('no')}"
        for key in ("stem", "explanation", "refs", "topic"):
            if not str(q.get(key, "")).strip():
                errors.append(f"{qid}:{key}")
        if q.get("domain") not in doms:
            errors.append(f"{qid}:domain")
        opts, ans, kind = q.get("options", []), q.get("answer", []), q.get("type")
        want = 4 if kind == "single" else 5
        if kind not in ("single", "multi") or len(opts) != want:
            errors.append(f"{qid}:type/選択肢数")
        if any(not o.get("text", "").strip() or not o.get("why", "").strip() for o in opts):
            errors.append(f"{qid}:option.text/why")
        if len({o.get("text") for o in opts}) != len(opts):
            errors.append(f"{qid}:選択肢の重複")
        if not ans or ans != sorted(set(ans)) or any(a not in LETTERS[:len(opts)] for a in ans):
            errors.append(f"{qid}:answer")
        if kind == "single" and len(ans) != 1:
            errors.append(f"{qid}:single の正解数")
        if kind == "multi" and (q.get("pick") != len(ans) or not 2 <= len(ans) < len(opts)):
            errors.append(f"{qid}:pick")
    check(not errors, "必須項目と構造（単一は 4 択、複数は 5 択、全選択肢に解説）", ", ".join(errors) or "OK")
    if errors:
        return
    check(len({q["stem"] for q in qs}) == len(qs), "設問文の重複がない")
    # 解説の書き出し（正解／誤り）と正解記号の食い違い（並べ替え時の取り違え）を検出する
    bad = [f"S{q['set']}-Q{q['no']}:{LETTERS[i]}" for q in qs for i, o in enumerate(q["options"])
           if not o["why"].startswith("正解" if LETTERS[i] in q["answer"] else "誤り")]
    check(not bad, "各選択肢の解説の書き出し（正解／誤り）が正解記号と一致", ", ".join(bad) or "OK")

    multi = [q for q in qs if q["type"] == "multi"]
    singles = [q for q in qs if q["type"] == "single"]
    check(15 <= len(multi) <= 18, "複数選択が全体の約 1/3（15〜18 問）", f"{len(multi)} 問")
    per_set = {k: sum(q["type"] == "multi" for q in v) for k, v in sorted(by_set.items())}
    check(all(3 <= n <= 4 for n in per_set.values()), "複数選択 各セット 3〜4 問", str(per_set))
    bad = [f"S{q['set']}-Q{q['no']}" for q in multi if not q["stem"].endswith(f"（{q['pick']} つ選択）")]
    check(not bad, "複数選択の設問末尾に「（N つ選択）」", ", ".join(bad) or "OK")
    bad = [f"S{q['set']}-Q{q['no']}" for q in singles if "つ選択）" in q["stem"]]
    check(not bad, "単一選択の設問に選択数の指定がない", ", ".join(bad) or "OK")

    # 配点比（全体とセットごと）
    # 全体（50 問）は公式配点の範囲に厳密に収める。10 問のセットでは、4 領域すべてを同時に範囲内に
    # 収める整数解がない（最小 2+3+2+2=9 問）ため、セットは各領域とも「範囲を整数に丸めた上下 ±1 問」を許容し、
    # かつ範囲外の領域がセットあたり 1 つ以内であることを確認する。
    cnt_all = Counter(q["domain"] for q in qs)
    ok = all(lo <= cnt_all[k] * 100 / len(qs) <= hi for k, (lo, hi) in WEIGHTS.items())
    check(ok, "全体のドメイン配分が公式配点の範囲内", dict(sorted(cnt_all.items())))
    for k, v in sorted(by_set.items()):
        cnt = Counter(x["domain"] for x in v)
        out = [d for d, (lo, hi) in WEIGHTS.items() if not lo <= cnt[d] * 100 / len(v) <= hi]
        near = all(int(lo * len(v) / 100) <= cnt[d] <= -(-hi * len(v) // 100) for d, (lo, hi) in WEIGHTS.items())
        check(near and len(out) <= 1, f"Set{k} のドメイン配分が公式配点に沿う（10 問では整数化のため 1 領域のみ +1 問を許容）",
              f"{dict(sorted(cnt.items()))} 範囲外={out or 'なし'}")

    # 長さバランス
    single_err, multi_err, diff_err, max_diff = [], [], [], 0
    for q in qs:
        qid = f"S{q['set']}-Q{q['no']}"
        lens = [base.plain_len(o["text"]) for o in q["options"]]
        right = [lens[LETTERS.index(a)] for a in q["answer"]]
        wrong = [n for i, n in enumerate(lens) if LETTERS[i] not in q["answer"]]
        max_diff = max(max_diff, max(lens) - min(lens))
        if max(lens) - min(lens) > MAX_LEN_DIFF:
            diff_err.append(f"{qid}({lens})")
        if q["type"] == "single":
            if right[0] > max(wrong):
                single_err.append(f"{qid}:単独最長{lens}")
            if right[0] < min(wrong):
                single_err.append(f"{qid}:単独最短{lens}")
        elif min(right) > max(wrong) or sum(right) / len(right) > sum(wrong) / len(wrong) + 6:
            multi_err.append(f"{qid}{q['answer']}{lens}")
    check(not single_err, "単一選択: 正解が単独最長／単独最短でない", ", ".join(single_err) or "OK")
    check(not multi_err, "複数選択: 正解だけが長くない（全不正解超えなし・平均差 6 字以内）", ", ".join(multi_err) or "OK")
    check(not diff_err, f"設問内の選択肢長差 ≤ {MAX_LEN_DIFF} 字", ", ".join(diff_err) or f"最大 {max_diff} 字")
    longest = sum(base.plain_len(q["options"][LETTERS.index(q["answer"][0])]["text"])
                  == max(base.plain_len(o["text"]) for o in q["options"]) for q in singles)
    check(longest <= len(singles) * 0.45, "単一選択: 正解が最長（同率含む）の割合 ≤ 45%", f"{longest}/{len(singles)}")

    # 正解位置の偏り
    sc = Counter(q["answer"][0] for q in singles)
    check(all(0.18 <= sc[k] / len(singles) <= 0.32 for k in "ABCD"), "単一選択の正解記号 A〜D が均等（各 18〜32%）",
          ", ".join(f"{k}={sc[k]}" for k in "ABCD"))
    mc = Counter(a for q in multi for a in q["answer"])
    check(all(mc[k] >= 4 for k in LETTERS), "複数選択の正解記号 A〜E が各 4 回以上", ", ".join(f"{k}={mc[k]}" for k in LETTERS))
    combos = Counter("".join(q["answer"]) for q in multi)
    check(max(combos.values()) <= 3, "複数選択の同じ正解の組み合わせは 3 回まで", str(dict(combos.most_common(3))))
    runs = []
    for k, v in sorted(by_set.items()):
        seq = [q["answer"][0] for q in sorted(v, key=lambda x: x["no"]) if q["type"] == "single"]
        runs += [f"Set{k}:{seq[i]}" for i in range(len(seq) - 2) if len(set(seq[i:i + 3])) == 1]
    check(not runs, "同一セット内で単一選択の同じ正解記号が 3 連続しない", ", ".join(runs) or "OK")

    print("\n[内訳]")
    for k, v in sorted(by_set.items()):
        cnt = Counter(q["domain"] for q in v)
        print(f"  Set{k}: 単一 {PER_SET - per_set[k]} / 複数 {per_set[k]} | " + " ".join(f"{x}={cnt[x]}" for x in WEIGHTS))
    total_dom = Counter(q["domain"] for q in qs)
    print("  全体: " + " ".join(f"{x}={total_dom[x]}" for x in WEIGHTS) + f" | 単一 {len(singles)} / 複数 {len(multi)}")


def build_html(d: dict) -> str:
    pl = base.build_payload(d)
    pl["storageKey"] = STORAGE_KEY
    base.check_markup(pl)
    payload = json.dumps(pl, ensure_ascii=False).replace("</", "<\\/")
    meta = d["meta"]
    domains = " ／ ".join(f"{k} {v['name']} {v['weight']}" for k, v in meta["domains"].items())
    js = replace_once(base.JS, "（公式の合格点は 1,000 点中 700 点のスケールスコア）", "（公式の合格点はスケールスコア 700。正答率とは一致しません）")
    # 狭い画面でもバッジや長いコード片がはみ出さないようにする
    css = base.CSS + ".bd{white-space:normal}.opt>span:last-child{min-width:0;overflow-wrap:anywhere}\n"
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(meta['title'])}</title>
<style>{css}</style>
</head>
<body>
<div class="wrap">
<header class="hero">
<h1>{html.escape(meta['title'])}</h1>
<p>本番相当レベル。各セット 10 問（単一選択＋複数選択 3〜4 問）で、4 つのスキル領域を公式配点比に沿って出題します（10 問では整数化のため、各セットで 1 領域が 3 問になります）。</p>
<p>使い方: 選択 →「答え合わせ」で解説表示。セット単位の「まとめて採点」も可。解答はこのブラウザ（localStorage）に保存されます。</p>
<p class="src">出題範囲: {html.escape(domains)}<br>根拠: {html.escape(meta['basis'])}。{html.escape(meta['note'])}</p>
</header>
<nav class="tabs" id="tabs" aria-label="セット切替"></nav>
<main id="main"></main>
<footer>SC-500 本番水準 練習問題 {html.escape(meta['version'])}（オリジナル問題）。保存キー: <code>{STORAGE_KEY}</code>。生成: sc-500/scripts/build_mock_exam.py ← mock_exam_data.json（HTML は直接編集しない）。</footer>
</div>
<script type="application/json" id="exam-data">{payload}</script>
<script>{js}</script>
</body>
</html>
"""


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    validate_data(d)
    if all(ok for ok, _, _ in base.results):
        text = build_html(d)
        base.validate_html(text)
        if all(ok for ok, _, _ in base.results):
            OUT.write_text(text, encoding="utf-8")
    print("\n[自動検証]")
    fails = 0
    for ok, name, detail in base.results:
        fails += not ok
        print(f"  {'PASS' if ok else 'FAIL'}  {name}" + (f" — {detail}" if detail else ""))
    print(f"\n結果: {len(base.results) - fails} PASS / {fails} FAIL" + ("" if fails else f"  出力: {OUT.name}（{OUT.stat().st_size:,} bytes）"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
