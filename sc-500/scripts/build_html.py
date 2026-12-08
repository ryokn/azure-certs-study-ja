#!/usr/bin/env python3
"""SC-500 学習ガイド: 正本の Markdown 4 本から閲覧用の単一 HTML を生成する。

使い方:
    python3 sc-500/scripts/build_html.py
    python3 gh-300/scripts/validate_html.py sc-500/sc-500-study-guide.html   # 生成物の検証

Markdown 変換と CSS / JS は gh-300/scripts/build_html.py を再利用する（標準ライブラリのみ）。
ここで持つのは、4 本のノートの結合、Markdown リンクの変換、SC-500 用の図だけ。
"""
from __future__ import annotations

import html
import importlib.util
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "sc-500-study-guide.html"
REPO_BLOB = "https://github.com/ryokn/azure-certs-study-ja/blob/main/sc-500/"

_spec = importlib.util.spec_from_file_location("gh300_build_html", ROOT.parent / "gh-300" / "scripts" / "build_html.py")
base = importlib.util.module_from_spec(_spec)
sys.dont_write_bytecode = True
_spec.loader.exec_module(base)

# (ファイル名の番号, 章タイトル, 配点, ラベル)
CHAPTERS = [
    ("1", "1 ID・アクセス・ガバナンスの管理", "20–25%", "領域 1"),
    ("2", "2 ストレージ・データベース・ネットワークの保護", "25–30%", "領域 2・最大配点"),
    ("3", "3 コンピュートと AI のセキュリティ", "20–25%", "領域 3"),
    ("4", "4 セキュリティ態勢の管理と監視", "20–25%", "領域 4"),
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
    rows = [("1 ID・アクセス・ガバナンス", 20, 25, BLUE), ("2 ストレージ・DB・ネットワーク", 25, 30, VIOLET),
            ("3 コンピュートと AI", 20, 25, GREEN), ("4 態勢の管理と監視", 20, 25, AMBER)]
    b = [heading("出題ドメインと配点（公式スタディガイド 2026-12-08 参照）")]
    for i, (name, lo, hi, (_, c)) in enumerate(rows):
        y = 48 + i * 44
        b.append(base._t(300, y + 21, name, 14, "bold", anchor="end"))
        b.append(f'<rect x="312" y="{y}" width="{lo * 12}" height="30" rx="6" fill="{c}"/>')
        b.append(f'<rect x="{312 + lo * 12}" y="{y}" width="{(hi - lo) * 12}" height="30" rx="6" fill="{c}" opacity="0.35"/>')
        b.append(base._t(322 + hi * 12, y + 21, f"{lo}–{hi}%", 14, "bold", c, "start"))
    b.append(base._t(400, 244, "濃い部分＝最小配点、薄い部分＝最大配点までの幅。合格はスケールスコア 700 以上", 12.5, fill="#64748b"))
    return figure(258, "出題ドメインと配点の棒グラフ", *b)


def fig_ca_flow():
    return figure(250, "条件付きアクセスの評価の流れの図", heading("条件付きアクセスの評価の流れ"),
                  row(46, 84, [(BLUE, "① サインイン", "ユーザー・ワークロード", "対象アプリ"), (VIOLET, "② 割り当ての評価", "場所・デバイス", "リスク・アプリ"),
                               (AMBER, "③ アクセス制御", "ブロック・MFA", "認証強度・準拠デバイス"), (GREEN, "④ セッション", "サインイン頻度", "CAE")], 28, True),
                  row(150, 84, [(SLATE, "該当するポリシーは", "すべて満たす", "ブロックが最優先"), (RED, "導入の順序", "Report-only → What If", "→ 有効化"),
                                (SLATE, "除外", "緊急アクセス", "アカウントのみ")]))


def fig_kv_access():
    return figure(250, "Key Vault のアクセス制御の層の図", heading("Key Vault: 誰が・どこから・何を"),
                  row(46, 84, [(BLUE, "管理プレーン", "コンテナーの作成・設定", "Contributor 等"), (VIOLET, "データプレーン", "キー・シークレット・証明書", "RBAC（推奨）"),
                               (GREEN, "ネットワーク", "ファイアウォール", "プライベート接続")], 20),
                  row(150, 84, [(AMBER, "論理的な削除", "常時有効", "7〜90 日"), (RED, "消去保護", "無効化できない", "CMK では必須"),
                                (SLATE, "診断ログ", "AuditEvent", "Defender for Key Vault")], 20))


def fig_storage_access():
    return figure(150, "ストレージのアクセス手段の安全性の図", heading("アクセス手段（安全な順）"),
                  row(46, 92, [(GREEN, "Entra ID ＋ RBAC", "推奨", "共有キーは無効化"), (BLUE, "ユーザー委任 SAS", "Entra 資格情報で署名", "最大 7 日"),
                               (AMBER, "キー署名の SAS", "アカウントキーで署名", "保存済みポリシーで取消"), (RED, "共有キー", "全権限", "避ける")], 12))


def fig_sql_layers():
    return figure(150, "Azure SQL の保護の層の図", heading("Azure SQL の保護の層"),
                  row(46, 92, [(BLUE, "ネットワーク", "ファイアウォール", "プライベート接続"), (VIOLET, "認証", "Entra のみ認証"),
                               (GREEN, "暗号化", "TDE（保存時）", "Always Encrypted"), (AMBER, "データ保護", "動的マスク", "行レベル"),
                               (SLATE, "監査・検出", "Auditing", "Defender")], 10))


def fig_private_link():
    return figure(150, "プライベートエンドポイントと Private Link サービスの図", heading("利用者側と提供者側"),
                  row(46, 92, [(BLUE, "利用者の VNet", "プライベートエンドポイント", "（NIC ＋ プライベート IP）"), (SLATE, "Private Link", "Microsoft バックボーン", "公開インターネットを経由しない"),
                               (GREEN, "接続先", "PaaS のサブリソース", "または Private Link サービス")], 28, True))


def fig_ai_layers():
    return figure(250, "AI セキュリティの 5 つの層の図", heading("AI セキュリティの層"),
                  row(46, 84, [(BLUE, "データ", "Purview DSPM", "過剰共有の是正"), (VIOLET, "ID", "Entra Agent ID", "条件付きアクセス"),
                               (GREEN, "実行時", "Defender", "Copilot Studio 保護")], 20),
                  row(150, 84, [(AMBER, "ゲートウェイ", "API Management", "AI Gateway"), (RED, "ガードレール", "Foundry", "入力・ツール・出力")], 20))


def fig_defender_plans():
    return figure(250, "Defender for Cloud の構成の図", heading("Defender for Cloud の 2 本柱"),
                  row(46, 84, [(BLUE, "CSPM（態勢）", "基礎（無料）", "セキュアスコア・推奨事項"), (VIOLET, "Defender CSPM（有料）", "攻撃パス分析", "セキュリティエクスプローラー")], 20),
                  row(150, 84, [(GREEN, "ワークロード保護", "Servers・Containers", "Storage・Databases"), (AMBER, "マルチクラウド", "AWS・GCP コネクタ", "Arc で サーバーを接続")], 20))


def fig_sentinel_flow():
    return figure(250, "Microsoft Sentinel のデータの流れの図", heading("収集 → 検知 → 対応"),
                  row(46, 84, [(SLATE, "ソース", "Azure・M365", "Syslog・CEF・Windows"), (BLUE, "収集", "コネクタ", "AMA ＋ DCR"),
                               (VIOLET, "ワークスペース", "分析ルール", "インシデント"), (GREEN, "対応", "自動化ルール", "プレイブック")], 28, True),
                  row(150, 84, [(AMBER, "対話型の保持", "30 日〜2 年"), (RED, "総保持（長期）", "最大 12 年", "データレイク階層"),
                                (SLATE, "カスタム", "_CL テーブル", "変換 transformKql")]))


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
        "title: SC-500 学習ガイド（Cloud and AI Security Engineer Associate）",
        "subtitle: Implementing End-to-End Security Controls for Cloud and AI Workloads",
        "source: Microsoft Learn SC-500 Study Guide（ページのメタ情報上の最終更新 2026-11-30。ページに「Skills measured as of」の日付表記なし）と各製品の公式ドキュメント",
        "checked: 2026-12-08",
        "---",
        "# SC-500 学習ガイド",
        "## 0 試験の全体像",
        "<!-- fig:domains -->",
        "- 4 章は試験の 4 つのスキル領域に対応する。配点が最も大きいのは領域 2（25〜30%）",
        "- 公式の出題項目（サブスキルとその箇条書き）は、各章の見出しと 1 対 1 で対応させている",
        "- 合格はスケールスコア 700 以上。AZ-500 の後継で、**AI ワークロードのセキュリティ**（領域 3）と **Security Copilot**（領域 4）が加わった",
        "",
        "| 領域 | 配点 | 主な内容 |",
        "|---|---|---|",
        "| 1 ID・アクセス・ガバナンス | 20–25% | Entra ID、Key Vault、Azure Policy、RBAC、ロック、バックアップ保護、IaC |",
        "| 2 ストレージ・DB・ネットワーク | 25–30% | ストレージ、Azure SQL、NSG／AVNM／Firewall／VPN／Private Link |",
        "| 3 コンピュート | 20–25% | AI（Agent ID、ガードレール）、VM、コンテナー、PaaS、WAF、APIM |",
        "| 4 態勢の管理と監視 | 20–25% | Defender for Cloud、Sentinel、Security Copilot |",
    ]
    for num, title, weight, label in CHAPTERS:
        (path,) = ROOT.glob(f"SC-500_{num}_*.md")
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
    js = base.JS.replace("gh300-guide-checks-v1", "sc500-guide-checks-v1")
    doc = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="generator" content="sc-500/scripts/build_html.py">
<title>{html.escape(meta["title"])}</title><style>{base.CSS}</style></head>
<body><div class="topbar"><b>SC-500 学習ガイド</b><button id="navbtn" type="button">目次</button></div>
<div class="layout">{"".join(nav)}</ol></nav><main>{body}
<footer>このページは sc-500/ の Markdown 4 本（正本）から自動生成されています（直接編集しないでください）。</footer></main></div>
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
