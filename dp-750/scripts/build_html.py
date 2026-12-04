#!/usr/bin/env python3
"""DP-750 学習ガイド: 正本の Markdown 4 本から閲覧用の単一 HTML を生成する。

使い方:
    python3 dp-750/scripts/build_html.py
    python3 gh-300/scripts/validate_html.py dp-750/dp-750-study-guide.html   # 生成物の検証

Markdown 変換と CSS / JS は gh-300/scripts/build_html.py を再利用する（標準ライブラリのみ）。
ここで持つのは、4 本のノートの結合、Markdown リンクの変換、DP-750 用の図だけ。
"""
from __future__ import annotations

import html
import importlib.util
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "dp-750-study-guide.html"
REPO_BLOB = "https://github.com/ryokn/azure-certs-study-ja/blob/main/dp-750/"

_spec = importlib.util.spec_from_file_location("gh300_build_html", ROOT.parent / "gh-300" / "scripts" / "build_html.py")
base = importlib.util.module_from_spec(_spec)
sys.dont_write_bytecode = True
_spec.loader.exec_module(base)

# (ファイル名の番号, 章タイトル, 配点, ラベル)
CHAPTERS = [
    ("1", "1 環境のセットアップと構成", "15–20%", "領域 1"),
    ("2", "2 Unity Catalog のセキュリティとガバナンス", "15–20%", "領域 2"),
    ("3", "3 データの準備と処理", "30–35%", "領域 3・重点"),
    ("4", "4 パイプラインとワークロードのデプロイと保守", "30–35%", "領域 4・重点"),
]
BLUE, VIOLET, GREEN, AMBER, RED, SLATE = (
    ("#eff6ff", "#2563eb"), ("#f5f3ff", "#7c3aed"), ("#ecfdf5", "#059669"),
    ("#fff7ed", "#ea580c"), ("#fef2f2", "#dc2626"), ("#f8fafc", "#475569"))


# ---------------------------------------------------------------- 図
def card(x, y, w, h, color, title, *lines):
    fill, stroke = color
    out = [base._box(x, y, w, h, fill, stroke), base._t(x + w / 2, y + 24, title, 14, "bold", stroke)]
    out += [base._t(x + w / 2, y + 46 + i * 19, s, 12.5) for i, s in enumerate(lines)]
    return "".join(out)


def heading(text):
    return base._t(400, 25, text, 17, "bold")


def row(y, h, cards, gap=14, arrows=False):
    """横幅 800 に等幅のカードを並べる。arrows=True なら左から右へ矢印でつなぐ。"""
    w = (780 - gap * (len(cards) - 1)) / len(cards)
    out = []
    for i, (color, title, *lines) in enumerate(cards):
        x = 10 + i * (w + gap)
        out.append(card(x, y, w, h, color, title, *lines))
        if arrows and i:
            out.append(base._arrow(x - gap, y + h / 2, x - 3, y + h / 2))
    return "".join(out)


def figure(height, label, *parts):
    return base.svg(800, height, "".join(parts), label)


def fig_domains():
    rows = [("1 環境のセットアップ", 15, 20, BLUE), ("2 セキュリティとガバナンス", 15, 20, VIOLET),
            ("3 データの準備と処理", 30, 35, GREEN), ("4 デプロイと保守", 30, 35, AMBER)]
    b = [heading("出題ドメインと配点（Skills measured as of March 11, 2026）")]
    for i, (name, lo, hi, (_, c)) in enumerate(rows):
        y = 48 + i * 44
        b.append(base._t(252, y + 21, name, 14, "bold", anchor="end"))
        b.append(f'<rect x="264" y="{y}" width="{lo * 12}" height="30" rx="6" fill="{c}"/>')
        b.append(f'<rect x="{264 + lo * 12}" y="{y}" width="{(hi - lo) * 12}" height="30" rx="6" fill="{c}" opacity="0.35"/>')
        b.append(base._t(274 + hi * 12, y + 21, f"{lo}–{hi}%", 14, "bold", c, "start"))
    b.append(base._t(400, 244, "濃い部分＝最小配点、薄い部分＝最大配点までの幅。合格はスケールスコア 700 以上", 12.5, fill="#64748b"))
    return figure(258, "出題ドメインと配点の棒グラフ", *b)


def fig_hierarchy():
    return figure(250, "Unity Catalog の階層とストレージの図", heading("Unity Catalog の階層と、データの置き場所"),
                  row(46, 76, [(SLATE, "メタストア", "リージョンごと"), (BLUE, "カタログ", "分離の単位"),
                               (VIOLET, "スキーマ", "整理の単位"), (GREEN, "オブジェクト", "テーブル・ビュー", "ボリューム・関数")], 28, True),
                  row(146, 92, [(GREEN, "マネージド", "UC が保存場所とファイルを管理", "優先順位: スキーマ ＞ カタログ ＞ メタストア"),
                                (AMBER, "外部", "外部ロケーション", "＝ クラウドパス ＋ ストレージ資格情報")]))


def fig_compute():
    return figure(240, "コンピュート種別の選び方の図", heading("コンピュート種別の選び方"),
                  row(46, 84, [(BLUE, "定期の本番バッチ", "ジョブコンピュート", "完了で自動終了"),
                               (VIOLET, "BI・SQL 分析", "SQL ウェアハウス"),
                               (GREEN, "運用負荷を下げたい", "サーバーレス", "起動が速い")]),
                  row(144, 84, [(AMBER, "ML ランタイム・GPU・R・RDD", "専用アクセスモードの", "クラシックコンピュート"),
                                (SLATE, "複数人で共用しつつ統制", "標準アクセスモード"),
                                (RED, "作れる構成を制限", "コンピュートポリシー")]))


def fig_identity():
    return figure(150, "認証手段の使い分けの図", heading("どの認証手段を使うか"),
                  row(46, 92, [(BLUE, "自動化の実行主体", "サービスプリンシパル", "ジョブ・CI/CD"),
                               (GREEN, "ADLS への接続", "マネージド ID", "＋ ストレージ資格情報"),
                               (VIOLET, "他のクラウドサービス", "サービス資格情報"),
                               (AMBER, "パスワード・API キー", "シークレット", "（Key Vault 連携など）")]))


def fig_access():
    return figure(250, "Unity Catalog のアクセス制御の層の図", heading("アクセス制御の層（上から順に絞り込む）"),
                  row(46, 84, [(BLUE, "① 通り道", "USE CATALOG", "USE SCHEMA"), (VIOLET, "② オブジェクト", "SELECT / MODIFY など"),
                               (GREEN, "③ 行", "行フィルター"), (AMBER, "④ 列", "列マスク")], 28, True),
                  row(150, 84, [(SLATE, "テーブル単位で設定", "ALTER TABLE ... SET", "ROW FILTER / MASK"),
                                (RED, "タグで一括適用（ABAC）", "CREATE POLICY ＋ 管理タグ", "下位の所有者は外せない"),
                                (SLATE, "加工して公開", "動的ビュー")]))


def fig_ingest():
    return figure(240, "取り込み方式の選び方の図", heading("取り込み方式の選び方"),
                  row(46, 84, [(BLUE, "SaaS・DB からコードなし", "Lakeflow Connect"),
                               (GREEN, "ストレージに届くファイル", "Auto Loader", "大量・継続"),
                               (VIOLET, "SQL で簡潔にバッチ", "COPY INTO", "読み込み済みは飛ばす")]),
                  row(144, 84, [(AMBER, "Event Hubs / Kafka", "Structured Streaming", "Kafka コネクタ"),
                                (RED, "変更データの反映", "AUTO CDC", "順序列で SCD 1 / 2"),
                                (SLATE, "既存の ADF 資産", "Azure Data Factory")]))


def fig_quality():
    return figure(150, "データ品質の手段と違反時の動作の図", heading("違反したときに何が起きるか"),
                  row(46, 92, [(GREEN, "expect（warn）", "行は書き込む", "件数を記録"),
                               (AMBER, "expect_or_drop", "違反行を破棄"),
                               (RED, "expect_or_fail", "更新を失敗させる"),
                               (VIOLET, "テーブル制約", "NOT NULL / CHECK", "書き込み全体が失敗"),
                               (SLATE, "PK / FK / UNIQUE", "強制されない")], 10))


def fig_medallion():
    return figure(150, "メダリオンアーキテクチャの図", heading("典型的な処理順序（メダリオン）"),
                  row(46, 92, [(SLATE, "ソース", "ファイル・DB", "イベント"), (AMBER, "Bronze", "生データを保持", "追記中心"),
                               (BLUE, "Silver", "型・重複・品質", "結合と整形"), (GREEN, "Gold", "集計・提供", "BI / ML")], 28, True))


def fig_bundle():
    return figure(240, "バンドルによる CI/CD の流れの図", heading("バンドルによる CI/CD の流れ"),
                  row(46, 84, [(SLATE, "Git", "ブランチ → PR", "レビュー"), (BLUE, "validate", "構成の検証"),
                               (VIOLET, "deploy -t test", "テスト環境", "結合・E2E テスト"), (GREEN, "deploy -t prod", "本番環境")], 28, True),
                  row(144, 84, [(AMBER, "認証", "手元: OAuth U2M", "CI: サービスプリンシパル（M2M）"),
                                (RED, "環境差分", "targets と variables", "dev はスケジュールを一時停止")]))


def fig_tuning():
    return figure(150, "性能問題の症状と対処の図", heading("症状から原因を切り分ける"),
                  row(46, 92, [(RED, "スキュー", "一部タスクだけ長い", "AQE・キー見直し"),
                               (AMBER, "スピル", "ディスクへ退避", "メモリ・分割数"),
                               (VIOLET, "シャッフル過多", "ノード間の移動", "ブロードキャスト結合"),
                               (BLUE, "小ファイル", "読み取りが遅い", "OPTIMIZE")]))


base.FIGS = {n[4:]: f for n, f in list(globals().items()) if n.startswith("fig_")}

# ---------------------------------------------------------------- Markdown
_inline = base.inline


def inline_with_links(s: str) -> str:
    """base.inline に [text](url) の変換を足す。相対リンク（別ノート）は GitHub 上の Markdown へ向ける。"""
    links: list[str] = []

    def keep(m):
        text, url = m.group(1), m.group(2)
        if not url.startswith(("http://", "https://", "#")):
            url = REPO_BLOB + quote(url)
        links.append(f'<a href="{html.escape(url)}" target="_blank" rel="noopener">{_inline(text)}</a>')
        return f"\x01{len(links) - 1}\x01"

    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", keep, s)
    return re.sub(r"\x01(\d+)\x01", lambda m: links[int(m.group(1))], _inline(s))


base.inline = inline_with_links


def demote(md: str) -> str:
    """ノート 1 本を 1 章にするため、H1 を捨てて見出しを 1 段下げる（コードブロック内は触らない）。"""
    out, in_code = [], False
    for line in md.splitlines():
        if line.startswith("```"):
            in_code = not in_code
        m = None if in_code else re.match(r"^(#{1,4})\s+(.*)$", line)
        if m and len(m.group(1)) == 1:
            continue
        if m:
            line = "#" * min(len(m.group(1)) + 1, 4) + " " + m.group(2)
        if not in_code and line.strip() == "---":
            continue
        # ノート冒頭のメタ情報は 1 行ずつ段落にする
        out.append(line)
        if not in_code and line.startswith("> **"):
            out.append(">")
    return "\n".join(out)


def compose() -> str:
    parts = [
        "---",
        "title: DP-750 学習ガイド（Azure Databricks Data Engineer Associate）",
        "subtitle: Implementing Data Engineering Solutions Using Azure Databricks",
        "source: Microsoft Learn DP-750 Study Guide「Skills measured as of March 11, 2026」（ページ最終更新 2026-10-28）と Azure Databricks ドキュメント",
        "checked: 2026-12-04",
        "---",
        "# DP-750 学習ガイド",
        "## 0 試験の全体像",
        "<!-- fig:domains -->",
        "- 4 章は試験の 4 つのスキル領域に対応する。配点の大きい 3・4 を重点的に確認する",
        "- 試験ガイドの表記と製品ドキュメントの名称が異なるものがある（下表）。どちらの表記でも分かるようにする",
        "",
        "| 試験ガイドの表記 | 参照日時点の製品ドキュメント |",
        "|---|---|",
        "| Databricks Asset Bundles | Declarative Automation Bundles |",
        "| Lakeflow Spark Declarative Pipelines | Lakeflow pipelines の表記も使われる |",
        "| Delta Sharing | OpenSharing |",
    ]
    for num, title, weight, label in CHAPTERS:
        (path,) = ROOT.glob(f"DP-750_{num}_*.md")
        parts += [f"## {title}", f"<!-- badge: {weight} | {label} -->", demote(path.read_text(encoding="utf-8"))]
    return "\n".join(parts) + "\n"


def build() -> None:
    meta, body, toc = base.convert(compose())
    nav, cards = ['<nav class="toc" aria-label="目次"><h2>目次（章・配点）</h2><ol>'], ['<div class="overview">']
    for c in toc:
        badge = ""
        if c["badge"]:
            badge = (f'<div class="tb"><span class="b-weight">{html.escape(c["badge"][0])}</span>'
                     f'<span class="b-label">{html.escape(c["badge"][1])}</span></div>')
        nav.append(f'<li><a href="#{c["id"]}"><div class="ct">{base.inline(c["title"])}</div>{badge}</a>')
        if c["subs"]:
            nav.append("<details><summary>節を表示</summary><ol>")
            nav += [f'<li><a href="#{a}">{base.inline(t)}</a></li>' for a, t in c["subs"]]
            nav.append("</ol></details>")
        nav.append("</li>")
        num, _, rest = c["title"].partition(" ")
        cards.append(f'<a href="#{c["id"]}"><div class="on">{html.escape(num)}</div><div class="ot">{base.inline(rest)}</div>{badge}</a>')
    body = body.replace("</header>", "</header>" + "".join(cards) + "</div>", 1)
    js = base.JS.replace("gh300-guide-checks-v1", "dp750-guide-checks-v1")
    doc = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="generator" content="dp-750/scripts/build_html.py">
<title>{html.escape(meta["title"])}</title><style>{base.CSS}</style></head>
<body><div class="topbar"><b>DP-750 学習ガイド</b><button id="navbtn" type="button">目次</button></div>
<div class="layout">{"".join(nav)}</ol></nav><main>{body}
<footer>このページは dp-750/ の Markdown 4 本（正本）から自動生成されています（直接編集しないでください）。</footer></main></div>
<a class="totop" href="#ch-0">▲ 上へ</a>
<script>{js}</script></body></html>
"""
    OUT.write_text(doc, encoding="utf-8")
    print(f"wrote {OUT.name} ({OUT.stat().st_size:,} bytes, chapters={len(toc)}, figures={body.count('<svg')})")
    # 変換漏れの自己チェック: コード以外に Markdown リンクが残っていないこと、定義した図がすべて使われていること
    visible = re.sub(r"(?s)<(pre|code|script|style|svg)\b.*?</\1>", "", doc)
    assert "](" not in visible, "未変換の Markdown リンクがある"
    assert body.count("<svg") == len(base.FIGS), "未使用または重複した図がある"


if __name__ == "__main__":
    build()
