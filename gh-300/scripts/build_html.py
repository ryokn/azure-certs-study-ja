#!/usr/bin/env python3
"""GH-300 学習ガイド: 正本 Markdown から閲覧用の単一 HTML を生成する。

使い方:
    python3 scripts/build_html.py            # gh-300-study-guide.md -> gh-300-study-guide.html
    python3 scripts/build_html.py IN.md OUT.html

外部ライブラリ不要（標準ライブラリのみ）。生成物は CDN 等に依存しない単一ファイル。
サポートする記法: 見出し / 段落 / 箇条書き（入れ子・チェックボックス）/ 番号付きリスト /
表 / コードブロック / 引用コールアウト（> [!TRAP] 等）/ インライン（`code` **bold** [NEW] URL）/
図プレースホルダ（<!-- fig:NAME -->）/ 章バッジ（<!-- badge: 配点 | ラベル -->）。
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_IN = ROOT / "gh-300-study-guide.md"
DEFAULT_OUT = ROOT / "gh-300-study-guide.html"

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


def fig_domains():
    rows = [("1 機能の使用", 25, 30, "#2563eb"), ("2 責任ある AI", 15, 20, "#7c3aed"),
            ("3 プライバシー・除外", 10, 15, "#dc2626"), ("4 データ・アーキテクチャ", 10, 15, "#0891b2"),
            ("5 プロンプト", 10, 15, "#059669"), ("6 生産性", 10, 15, "#d97706")]
    b = [_t(380, 28, "出題ドメインと配点（Skills measured as of August 7, 2026）", 17, "bold")]
    x0, scale = 230, 15
    for i, (name, lo, hi, c) in enumerate(rows):
        y = 52 + i * 44
        b.append(_t(x0 - 12, y + 21, name, 15, "bold", anchor="end"))
        b.append(f'<rect x="{x0}" y="{y}" width="{lo*scale}" height="30" rx="6" fill="{c}"/>')
        b.append(f'<rect x="{x0+lo*scale}" y="{y}" width="{(hi-lo)*scale}" height="30" rx="6" fill="{c}" opacity="0.35"/>')
        b.append(_t(x0 + hi * scale + 10, y + 21, f"{lo}–{hi}%", 15, "bold", c, "start"))
    b.append(_t(380, 330, "濃い部分＝最小配点、薄い部分＝最大配点までの幅", 13, fill="#64748b"))
    return svg(760, 345, "".join(b), "出題ドメインと配点の棒グラフ")


def fig_surfaces():
    b = [_t(400, 26, "Copilot が動く 3 つの面と管理の流れ", 17, "bold")]
    # policy column
    for i, (n, c) in enumerate([("Enterprise", "#1e3a8a"), ("Organization", "#2563eb"), ("Repository", "#60a5fa")]):
        y = 50 + i * 78
        b.append(_box(20, y, 170, 52, c, c))
        b.append(_t(105, y + 32, n, 16, "bold", "#ffffff"))
        if i < 2:
            b.append(_arrow(105, y + 52, 105, y + 76))
    b.append(_t(105, 290, "ポリシー・除外・席", 13, fill="#475569"))
    b.append(_t(105, 308, "は上から下へ", 13, fill="#475569"))
    surf = [("IDE", "補完 / Chat / Edits / エージェント", "#ecfdf5", "#059669"),
            ("CLI", "copilot（対話・-p・承認）", "#fef3c7", "#d97706"),
            ("GitHub.com / Mobile", "Chat / クラウドエージェント / レビュー / Spaces", "#eff6ff", "#2563eb")]
    for i, (n, d, f, s) in enumerate(surf):
        y = 50 + i * 88
        b.append(_box(260, y, 330, 66, f, s))
        b.append(_t(425, y + 28, n, 16, "bold", s))
        b.append(_t(425, y + 50, d, 13))
        b.append(_arrow(192, 76 + min(i, 2) * 78, 256, y + 33))
    b.append(_box(640, 110, 140, 110, "#f5f3ff", "#7c3aed"))
    b.append(_t(710, 145, "Copilot", 16, "bold", "#7c3aed"))
    b.append(_t(710, 168, "サービス", 14, "bold", "#7c3aed"))
    b.append(_t(710, 192, "（プロキシ＋LLM）", 12))
    for i in range(3):
        b.append(_arrow(592, 83 + i * 88, 636, 165))
    return svg(800, 325, "".join(b), "Copilot の利用面と管理階層の構成図")


def fig_planmatrix():
    plans = ["Free", "Pro系", "Business", "Enterprise"]
    feats = [("インライン補完 / Chat / エージェント / MCP", [1, 1, 1, 1]),
             ("クラウドエージェント・PR サマリー", [0, 1, 1, 1]),
             ("公開コード一致のブロック", [1, 1, 1, 1]),
             ("コンテンツ除外", [0, 0, 1, 1]),
             ("組織ポリシー管理・組織カスタム指示", [0, 0, 1, 1]),
             ("著作権補償（未改変の出力）", [0, 0, 1, 1]),
             ("学習に使われない（既定）", [0, 0, 1, 1])]
    b = [_t(400, 26, "プラン × 権限マトリクス（試験で問われる境目）", 17, "bold")]
    x0, cw = 360, 105
    for j, p in enumerate(plans):
        b.append(_box(x0 + j * cw, 42, cw - 6, 34, "#1e293b" if j < 2 else "#1d4ed8", "#0f172a", 6))
        b.append(_t(x0 + j * cw + (cw - 6) / 2, 65, p, 14, "bold", "#ffffff"))
    for i, (f, v) in enumerate(feats):
        y = 84 + i * 40
        fill = "#f8fafc" if i % 2 == 0 else "#ffffff"
        b.append(f'<rect x="10" y="{y}" width="{x0 + 4*cw - 16}" height="36" fill="{fill}"/>')
        b.append(_t(18, y + 23, f, 14, anchor="start"))
        for j, ok in enumerate(v):
            cx = x0 + j * cw + (cw - 6) / 2
            if ok:
                b.append(f'<circle cx="{cx}" cy="{y+18}" r="11" fill="#16a34a"/>' + _t(cx, y + 23, "✓", 14, "bold", "#ffffff"))
            else:
                b.append(f'<circle cx="{cx}" cy="{y+18}" r="11" fill="#e2e8f0"/>' + _t(cx, y + 23, "×", 14, "bold", "#94a3b8"))
    b.append(f'<line x1="{x0 + 2*cw - 3}" y1="40" x2="{x0 + 2*cw - 3}" y2="368" stroke="#dc2626" stroke-width="3" stroke-dasharray="7 5"/>')
    b.append(_t(x0 + 2 * cw - 3, 386, "← 個人プラン ｜ 組織プラン →", 14, "bold", "#dc2626"))
    return svg(800, 398, "".join(b), "プランごとの機能・権限マトリクス")


def fig_policy():
    b = [_t(400, 26, "ポリシーの委任と競合時の解決", 17, "bold")]
    b.append(_box(270, 44, 260, 50, "#1e3a8a", "#1e3a8a"))
    b.append(_t(400, 66, "Enterprise オーナー", 15, "bold", "#fff"))
    b.append(_t(400, 85, "有効 / 無効 / ポリシーなし（委任）", 12, fill="#dbeafe"))
    for x, n, s in [(110, "Org A", "機能 X = 有効"), (490, "Org B", "機能 X = 無効")]:
        b.append(_box(x, 130, 200, 50, "#eff6ff", "#2563eb"))
        b.append(_t(x + 100, 152, n, 15, "bold", "#1d4ed8"))
        b.append(_t(x + 100, 171, s, 13))
    b.append(_arrow(340, 95, 215, 127))
    b.append(_arrow(460, 95, 585, 127))
    b.append(_box(300, 210, 200, 44, "#fff7ed", "#ea580c"))
    b.append(_t(400, 238, "両方から席を持つユーザー", 14, "bold", "#c2410c"))
    b.append(_arrow(215, 182, 330, 208))
    b.append(_arrow(585, 182, 470, 208))
    b.append(_box(30, 280, 360, 92, "#ecfdf5", "#059669"))
    b.append(_t(210, 306, "最も緩い（least restrictive）", 15, "bold", "#047857"))
    b.append(_t(210, 330, "Chat・エージェントモード・CLI・クラウド", 13))
    b.append(_t(210, 351, "コードレビュー・MCP・Web 検索 など → 有効", 13))
    b.append(_box(410, 280, 360, 92, "#fef2f2", "#dc2626"))
    b.append(_t(590, 306, "最も厳しい（most restrictive）", 15, "bold", "#b91c1c"))
    b.append(_t(590, 330, "公開コード一致・Metrics API", 13))
    b.append(_t(590, 351, "ライセンスなしのレビュー許可 → 無効", 13))
    b.append(_arrow(360, 256, 240, 278))
    b.append(_arrow(440, 256, 560, 278))
    return svg(800, 385, "".join(b), "ポリシー委任と競合解決のフロー図")


def _flow(items, y, w, h, gap, x0, colors):
    out = []
    for i, (a, bb) in enumerate(items):
        x = x0 + i * (w + gap)
        f, s = colors[i % len(colors)]
        out.append(_box(x, y, w, h, f, s))
        out.append(_t(x + w / 2, y + h / 2 - 2, a, 14, "bold", s))
        if bb:
            out.append(_t(x + w / 2, y + h / 2 + 17, bb, 11.5))
        if i < len(items) - 1:
            out.append(_arrow(x + w + 2, y + h / 2, x + w + gap - 3, y + h / 2))
    return out


def fig_rai():
    b = [_t(400, 26, "責任ある利用の検証ループ（最終責任は人間）", 17, "bold")]
    items = [("① 生成", "提案・回答"), ("② 理解", "/explain で確認"), ("③ 検証", "テスト・スキャン"),
             ("④ 判断", "採用・修正・破棄"), ("⑤ 共有", "👍👎 フィードバック")]
    colors = [("#eff6ff", "#2563eb"), ("#f5f3ff", "#7c3aed"), ("#fef2f2", "#dc2626"), ("#ecfdf5", "#059669"), ("#fff7ed", "#ea580c")]
    b += _flow(items, 60, 128, 70, 30, 14, colors)
    b.append('<path d="M 720 132 C 720 200, 80 200, 78 136" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="6 5" marker-end="url(#ah)"/>')
    b.append(_t(400, 218, "次のプロンプトへ反映（反復）", 13, fill="#475569"))
    b.append(_t(400, 252, "6 原則: 公平性 / 信頼性と安全性 / プライバシーとセキュリティ / 包括性 / 透明性 / 説明責任", 13.5, "bold", "#334155"))
    return svg(800, 270, "".join(b), "責任ある AI 利用の検証ループ図")


def fig_exclusion():
    b = [_t(400, 26, "コンテンツ除外: 誰が設定し、何が止まるか", 17, "bold")]
    who = [("Enterprise オーナー", "AI controls → Copilot"), ("Org オーナー", "Org の席のユーザーに適用"), ("リポジトリ管理者", "管理する Org 所有リポジトリ")]
    for i, (n, d) in enumerate(who):
        y = 48 + i * 70
        b.append(_box(20, y, 220, 56, "#eff6ff", "#2563eb"))
        b.append(_t(130, y + 24, n, 14, "bold", "#1d4ed8"))
        b.append(_t(130, y + 44, d, 12))
        b.append(_arrow(242, y + 28, 300, 140))
    b.append(_box(304, 100, 170, 80, "#1e293b", "#0f172a"))
    b.append(_t(389, 132, "除外ルール", 15, "bold", "#fff"))
    b.append(_t(389, 154, "最大 30 分で反映", 12, fill="#cbd5e1"))
    stop = ["補完が出ない", "他ファイルの文脈にならない", "Chat の回答に使われない", "コードレビュー対象外"]
    for i, s in enumerate(stop):
        y = 46 + i * 46
        b.append(_box(540, y, 240, 36, "#ecfdf5", "#059669", 8))
        b.append(_t(660, y + 23, "✓ " + s, 13, "bold", "#047857"))
        b.append(_arrow(476, 140, 536, y + 18))
    b.append(_box(20, 262, 760, 64, "#fef2f2", "#dc2626"))
    b.append(_t(400, 286, "⚠ 限界: セキュリティ境界ではない", 14, "bold", "#b91c1c"))
    b.append(_t(400, 308, "IDE 経由の型情報・ホバー定義 / シンボリックリンク / リモート FS / サードパーティ MCP は防げない場合あり", 12.5))
    return svg(800, 338, "".join(b), "コンテンツ除外の設定者と効果・限界の図")


def fig_dataflow():
    b = [_t(400, 24, "提案のライフサイクル（往路 → 復路）", 17, "bold")]
    inbound = [("① HTTPS＋文脈", "カーソル前後・タブ・FIM"), ("② プロキシ", "GitHub 所有 Azure"),
               ("③ 有害フィルター", "ヘイト・個人データ"), ("④ LLM", "コード生成")]
    cin = [("#eff6ff", "#2563eb")]
    b.append(_t(20, 52, "往路 Inbound", 13, "bold", "#2563eb", "start"))
    b += _flow(inbound, 60, 168, 66, 30, 14, cin)
    b.append('<path d="M 700 128 L 700 160" stroke="#64748b" stroke-width="2.5" marker-end="url(#ah)"/>')
    outbound = [("⑥ 配信", "フィードバック"), ("⑤c 公開コード一致", "任意・約150文字"),
                ("⑤b 品質・脆弱性", "XSS / SQLi チェック"), ("⑤a 有害フィルター", "生成物を除去")]
    cout = [("#ecfdf5", "#059669")]
    b.append(_t(20, 184, "復路 Outbound（右から左へ）", 13, "bold", "#059669", "start"))
    xs = [14 + i * 198 for i in range(4)]
    for i, (a, d) in enumerate(outbound):
        x = xs[i]
        b.append(_box(x, 192, 168, 66, *cout[0]))
        b.append(_t(x + 84, 222, a, 14, "bold", "#059669"))
        b.append(_t(x + 84, 241, d, 11.5))
        if i > 0:
            b.append(_arrow(x - 2, 225, x - 27, 225))
    b.append(_box(200, 278, 400, 36, "#fef2f2", "#dc2626", 8))
    b.append(_t(400, 301, "不合格の応答は「切り詰め」または「破棄」（自動修正ではない）", 13, "bold", "#b91c1c"))
    return svg(800, 326, "".join(b), "Copilot のデータ処理フロー図")


def fig_retention():
    b = [_t(400, 26, "2 つの軸: 保持期間（どこから使ったか）× 学習利用（どのプランか）", 16, "bold")]
    b.append(_box(20, 46, 370, 230, "#f8fafc", "#334155"))
    b.append(_t(205, 74, "保持期間（Business / Enterprise 既定）", 14, "bold"))
    b.append(_box(40, 90, 330, 70, "#ecfdf5", "#059669"))
    b.append(_t(205, 118, "IDE の Chat・補完", 14, "bold", "#047857"))
    b.append(_t(205, 142, "プロンプト・提案 = 保持しない", 13))
    b.append(_box(40, 172, 330, 70, "#fff7ed", "#ea580c"))
    b.append(_t(205, 200, "GitHub.com・Mobile など", 14, "bold", "#c2410c"))
    b.append(_t(205, 224, "プロンプト・提案 = 28 日", 13))
    b.append(_t(205, 264, "エンゲージメントデータは 2 年", 12.5, fill="#475569"))
    b.append(_box(410, 46, 370, 230, "#f8fafc", "#334155"))
    b.append(_t(595, 74, "AI モデル学習への利用", 14, "bold"))
    b.append(_box(430, 90, 330, 70, "#eff6ff", "#2563eb"))
    b.append(_t(595, 118, "Business / Enterprise", 14, "bold", "#1d4ed8"))
    b.append(_t(595, 142, "使われない（契約で保護）", 13))
    b.append(_box(430, 172, 330, 70, "#fef2f2", "#dc2626"))
    b.append(_t(595, 200, "Free / Pro / Pro+ / Max", 14, "bold", "#b91c1c"))
    b.append(_t(595, 224, "2026-04-24〜 使われ得る（オプトアウト可）", 13))
    b.append(_t(595, 264, "設定: Allow GitHub to use my data…", 12.5, fill="#475569"))
    return svg(800, 290, "".join(b), "データ保持期間と学習利用の比較図")


def fig_prompt():
    b = [_t(400, 26, "プロンプト設計の体系", 17, "bold")]
    s4 = [("Single", "1 タスク"), ("Specific", "明示・詳細"), ("Short", "簡潔"), ("Surround", "周辺の文脈")]
    for i, (a, d) in enumerate(s4):
        x = 20 + i * 192
        b.append(_box(x, 220, 178, 62, "#ecfdf5", "#059669"))
        b.append(_t(x + 89, 246, a, 15, "bold", "#047857"))
        b.append(_t(x + 89, 268, d, 12.5))
    b.append(_t(400, 306, "土台: 4S の原則", 13, "bold", "#047857"))
    shots = [("zero-shot", "例 0"), ("one-shot", "例 1"), ("few-shot", "例 複数")]
    for i, (a, d) in enumerate(shots):
        x = 60 + i * 240
        b.append(_box(x, 120, 200, 60, "#eff6ff", "#2563eb"))
        b.append(_t(x + 100, 146, a, 15, "bold", "#1d4ed8"))
        b.append(_t(x + 100, 167, d, 12.5))
        if i < 2:
            b.append(_arrow(x + 202, 150, x + 236, 150))
    b.append(_t(400, 202, "例を増やすほど既存パターンへの一致度が上がる（再学習ではない）", 12.5, fill="#475569"))
    b.append(_box(150, 44, 500, 54, "#f5f3ff", "#7c3aed"))
    b.append(_t(400, 67, "チェーンプロンプト / 反復", 15, "bold", "#6d28d9"))
    b.append(_t(400, 87, "実装 → エラー処理 → テスト → ドキュメント（話題が変わったら新スレッド）", 12.5))
    return svg(800, 318, "".join(b), "プロンプト設計の階層図")


def fig_testflow():
    b = [_t(400, 26, "テスト生成の流れ（最後は人が確認）", 17, "bold")]
    items = [("① 対象選択", "関数・モジュール"), ("② /tests", "単体・統合テスト"), ("③ 追加", "エッジケース・assert"),
             ("④ 実行", "失敗は /fix 等"), ("⑤ 人の確認", "意図・カバレッジ")]
    colors = [("#eff6ff", "#2563eb"), ("#f5f3ff", "#7c3aed"), ("#fff7ed", "#ea580c"), ("#fef2f2", "#dc2626"), ("#ecfdf5", "#059669")]
    b += _flow(items, 56, 128, 70, 30, 14, colors)
    b.append(_t(400, 162, "エッジケース例: 空・null・境界値・異常値・巨大入力・同時実行", 13, fill="#334155"))
    return svg(800, 180, "".join(b), "テスト生成のフロー図")


def fig_cliflow():
    b = [_t(400, 24, "コマンドラインは 2 系統（試験では問題文のコマンドで切り分ける）", 16, "bold")]
    # left: old extension
    b.append(_box(16, 40, 368, 118, "#fff7ed", "#ea580c"))
    b.append(_t(200, 64, "GitHub Copilot in the CLI", 15, "bold", "#c2410c"))
    b.append(_t(200, 86, "GitHub CLI 拡張（単体バイナリではない）", 13, fill="#9a3412"))
    b.append(_t(200, 108, "gh copilot suggest / explain", 13, "bold", "#9a3412"))
    b.append(_t(200, 130, "コマンドの提案と解説が中心", 13, fill="#9a3412"))
    b.append(_t(200, 148, "2025-10-25 廃止（試験では今も出題され得る）", 12, fill="#7c2d12"))
    # right: new CLI
    b.append(_box(416, 40, 368, 118, "#ecfdf5", "#059669"))
    b.append(_t(600, 64, "GitHub Copilot CLI", 15, "bold", "#047857"))
    b.append(_t(600, 86, "単体コマンド copilot", 13, fill="#065f46"))
    b.append(_t(600, 108, "対話 / -p / ツール承認 / セッション", 13, "bold", "#065f46"))
    b.append(_t(600, 130, "ファイル編集・コマンド実行まで行うエージェント", 13, fill="#065f46"))
    b.append(_t(600, 148, "現行（拡張の後継）", 12, fill="#064e3b"))
    # flow title
    b.append(_t(400, 186, "旧拡張 suggest の流れ（既定では即実行しない）", 15, "bold", "#1e293b"))
    steps = [("① 自然言語", "やりたいことを伝える"),
             ("② ターゲット", "shell / git / gh"),
             ("③ 提案を表示", "確認してから次へ"),
             ("④ 対話メニュー", "Copy / Explain 等")]
    colors = [("#eff6ff", "#2563eb"), ("#f5f3ff", "#7c3aed"), ("#fffbeb", "#d97706"), ("#ecfdf5", "#059669")]
    x, y, w, h, gap = 16, 200, 172, 58, 18
    for i, ((t1, t2), (f, s)) in enumerate(zip(steps, colors)):
        xx = x + i * (w + gap)
        b.append(_box(xx, y, w, h, f, s, 8))
        b.append(_t(xx + w/2, y + 24, t1, 13, "bold", s))
        b.append(_t(xx + w/2, y + 44, t2, 12, fill="#334155"))
        if i < 3:
            b.append(_arrow(xx + w, y + h/2, xx + w + gap, y + h/2))
    # menu bar
    b.append(_t(400, 280, "提案後のメニュー（公式の表示名）", 13, "bold", "#334155"))
    menus = ["Copy command to clipboard", "Explain command", "Execute command",
             "Revise command", "Rate response", "Exit"]
    mw, mg, my = 122, 6, 292
    start = (800 - (6 * mw + 5 * mg)) / 2
    for i, name in enumerate(menus):
        xx = start + i * (mw + mg)
        fill, stroke = ("#fef3c7", "#d97706") if name.startswith("Execute") else ("#f8fafc", "#64748b")
        b.append(_box(xx, my, mw, 40, fill, stroke, 6))
        # split long labels onto two lines
        if "clipboard" in name:
            b.append(_t(xx + mw/2, my + 16, "Copy command", 10, "bold", "#334155"))
            b.append(_t(xx + mw/2, my + 30, "to clipboard", 10, fill="#334155"))
        else:
            b.append(_t(xx + mw/2, my + 25, name, 10, "bold", "#334155"))
    b.append(_t(400, 350, "Execute は公式エイリアス ghcs 経由。実行前に確認が入る（config で既定を変更可）", 12, fill="#64748b"))
    return svg(800, 368, "".join(b), "旧拡張と現行 CLI の比較、および suggest の確認フロー")


FIGS = {
    "domains": fig_domains, "surfaces": fig_surfaces, "cliflow": fig_cliflow, "planmatrix": fig_planmatrix, "policy": fig_policy,
    "rai": fig_rai, "exclusion": fig_exclusion, "dataflow": fig_dataflow, "retention": fig_retention,
    "prompt": fig_prompt, "testflow": fig_testflow,
}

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


CSS = r"""
:root{--bg:#f6f7fb;--card:#fff;--ink:#1f2937;--mute:#64748b;--line:#e2e8f0;--acc:#2563eb;--trap:#dc2626;--tip:#059669;--warn:#d97706;--note:#2563eb}
@media (prefers-color-scheme:dark){:root{--bg:#0f172a;--card:#111827;--ink:#e5e7eb;--mute:#94a3b8;--line:#334155}
 figure{background:#f8fafc!important} code{background:#1e293b!important;color:#e2e8f0!important}
 th{background:#1e293b!important} tr:nth-child(even) td{background:#0b1220!important}}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:64px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.8 "Hiragino Sans","Hiragino Kaku Gothic ProN","Noto Sans CJK JP","Noto Sans JP","Yu Gothic",Meiryo,system-ui,sans-serif;-webkit-text-size-adjust:100%}
.layout{display:grid;grid-template-columns:300px minmax(0,1fr);max-width:1320px;margin:0 auto}
nav.toc{position:sticky;top:0;height:100vh;overflow:auto;padding:18px 14px;border-right:1px solid var(--line);background:var(--card)}
nav.toc h2{font-size:15px;margin:0 0 10px;color:var(--mute)}
nav.toc ol{list-style:none;margin:0;padding:0}
nav.toc>ol>li{margin:0 0 8px}
nav.toc a{color:var(--ink);text-decoration:none;display:block;border-radius:8px;padding:6px 8px}
nav.toc a:hover,nav.toc a.active{background:rgba(37,99,235,.10)}
nav.toc .ct{font-weight:700;font-size:14px;line-height:1.5}
nav.toc .tb{display:flex;gap:6px;margin-top:3px}
nav.toc ol ol a{font-size:12.5px;color:var(--mute);padding:2px 8px 2px 18px}
nav.toc details summary{cursor:pointer;font-size:12px;color:var(--mute);padding-left:8px}
main{padding:24px clamp(14px,3vw,40px) 80px;min-width:0}
.hero{background:linear-gradient(135deg,#1e3a8a,#2563eb 60%,#7c3aed);color:#fff;border-radius:18px;padding:26px 24px;margin-bottom:22px}
.hero h1{margin:0 0 6px;font-size:clamp(22px,4vw,32px);line-height:1.35}.hero .sub{margin:0;opacity:.95}.hero .src{margin:10px 0 0;font-size:12.5px;opacity:.85}
.hero a{color:#fff}
.overview{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:10px;margin:0 0 22px}
.overview a{display:block;background:var(--card);border:1px solid var(--line);border-left:6px solid var(--acc);border-radius:12px;padding:10px 12px;color:var(--ink);text-decoration:none}
.overview a:hover{box-shadow:0 4px 14px rgba(0,0,0,.08)}.overview .on{font-size:12px;color:var(--mute)}.overview .ot{font-weight:700;font-size:14px;line-height:1.45}
section.chapter{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:6px clamp(14px,3vw,30px) 22px;margin:0 0 22px}
h2{font-size:clamp(20px,3vw,26px);border-bottom:3px solid var(--acc);padding-bottom:6px;margin:22px 0 8px}
h3{font-size:19px;margin:28px 0 8px;padding-left:10px;border-left:5px solid var(--acc)}
h4{font-size:16.5px;margin:22px 0 6px;color:#1d4ed8}
.badges{display:flex;gap:8px;flex-wrap:wrap;margin:4px 0 12px}
.b-weight,.b-label{font-size:12.5px;font-weight:700;border-radius:999px;padding:2px 10px;white-space:nowrap}
.b-weight{background:#1d4ed8;color:#fff}.b-label{background:#fee2e2;color:#991b1b}
.new{display:inline-block;font-size:11px;font-weight:700;background:#f59e0b;color:#fff;border-radius:6px;padding:0 6px;margin:0 3px;vertical-align:2px}
.tbl{overflow-x:auto;margin:12px 0;border:1px solid var(--line);border-radius:10px}
table{border-collapse:collapse;width:100%;font-size:14.5px;line-height:1.6}
th,td{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
th{background:#f1f5f9;position:sticky;top:0;white-space:nowrap}tr:nth-child(even) td{background:#fafbfd}
code{background:#eef2ff;color:#1e3a8a;border-radius:5px;padding:1px 5px;font:0.9em ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;word-break:break-word}
pre.code{background:#0f172a;color:#e2e8f0;border-radius:12px;padding:14px 16px;overflow-x:auto;font-size:13.5px;line-height:1.6;position:relative}
pre.code code{background:none!important;color:inherit!important;padding:0;word-break:normal}
pre.code[data-lang]:not([data-lang=""])::before{content:attr(data-lang);position:absolute;top:6px;right:10px;font-size:11px;color:#94a3b8}
figure{margin:14px 0;padding:10px;background:#f8fafc;border:1px solid var(--line);border-radius:14px}
svg.fig{width:100%;height:auto;display:block}
p.figcap{background:rgba(37,99,235,.07);border-radius:10px;padding:8px 12px;font-size:14.5px}
.callout{border-radius:12px;padding:10px 14px;margin:14px 0;border:1px solid;border-left-width:7px}
.callout .ct{font-weight:700;margin-bottom:4px;display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.callout .ck{font-size:12px;color:#fff;border-radius:6px;padding:1px 8px}
.callout p{margin:6px 0}.callout ul{margin:6px 0;padding-left:1.3em}
.callout.trap{background:#fef2f2;border-color:#fca5a5;border-left-color:var(--trap)}.callout.trap .ck{background:var(--trap)}
.callout.tip{background:#ecfdf5;border-color:#6ee7b7;border-left-color:var(--tip)}.callout.tip .ck{background:var(--tip)}
.callout.warn{background:#fffbeb;border-color:#fcd34d;border-left-color:var(--warn)}.callout.warn .ck{background:var(--warn)}
.callout.note,.callout.check{background:#eff6ff;border-color:#93c5fd;border-left-color:var(--note)}.callout.note .ck,.callout.check .ck{background:var(--note)}
@media (prefers-color-scheme:dark){.callout{color:#1f2937}.callout a{color:#1d4ed8}h4{color:#93c5fd}}
li.cb{list-style:none;margin-left:-1.2em}li.cb input{transform:scale(1.15);margin-right:6px}
a{color:var(--acc)}
.topbar{display:none}
.totop{position:fixed;right:14px;bottom:14px;background:var(--acc);color:#fff;border-radius:999px;padding:8px 14px;text-decoration:none;font-size:13px;box-shadow:0 4px 12px rgba(0,0,0,.2)}
footer{color:var(--mute);font-size:12.5px;text-align:center;margin-top:30px}
@media (max-width:900px){
 .layout{display:block}
 .topbar{display:flex;position:sticky;top:0;z-index:20;background:var(--card);border-bottom:1px solid var(--line);padding:10px 14px;align-items:center;justify-content:space-between}
 .topbar b{font-size:15px}.topbar button{font:inherit;font-size:14px;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:8px;padding:4px 12px}
 nav.toc{display:none;position:fixed;inset:48px 0 0 0;height:auto;z-index:19;border-right:0}
 body.nav-open nav.toc{display:block}
 table{font-size:13.5px}
 .overview{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media print{nav.toc,.topbar,.totop{display:none}.layout{display:block}section.chapter{break-inside:auto}}
"""

JS = r"""
document.getElementById('navbtn').addEventListener('click',()=>document.body.classList.toggle('nav-open'));
document.querySelectorAll('nav.toc a').forEach(a=>a.addEventListener('click',()=>document.body.classList.remove('nav-open')));
const links=[...document.querySelectorAll('nav.toc > ol > li > a')];
const obs=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){links.forEach(l=>l.classList.toggle('active',l.getAttribute('href')==='#'+e.target.id));}})},{rootMargin:'-20% 0px -70% 0px'});
document.querySelectorAll('section.chapter').forEach(s=>obs.observe(s));
const KEY='gh300-guide-checks-v1';
const boxes=[...document.querySelectorAll('li.cb input')];
try{const saved=JSON.parse(localStorage.getItem(KEY)||'[]');boxes.forEach((b,i)=>{b.checked=!!saved[i];});}catch(e){}
boxes.forEach(b=>b.addEventListener('change',()=>{try{localStorage.setItem(KEY,JSON.stringify(boxes.map(x=>x.checked)));}catch(e){}}));
"""


def build(src: Path, dst: Path) -> None:
    md = src.read_text(encoding="utf-8")
    meta, body, toc = convert(md)
    nav = ['<nav class="toc" aria-label="目次"><h2>目次（章・配点）</h2><ol>']
    cards = ['<div class="overview">']
    for c in toc:
        badge = ""
        if c["badge"]:
            badge = (f'<div class="tb"><span class="b-weight">{html.escape(c["badge"][0])}</span>'
                     f'<span class="b-label">{html.escape(c["badge"][1])}</span></div>')
        nav.append(f'<li><a href="#{c["id"]}"><div class="ct">{inline(c["title"])}</div>{badge}</a>')
        if c["subs"]:
            nav.append("<details><summary>節を表示</summary><ol>")
            nav += [f'<li><a href="#{a}">{inline(t)}</a></li>' for a, t in c["subs"]]
            nav.append("</ol></details>")
        nav.append("</li>")
        num, _, rest = c["title"].partition(" ")
        cards.append(f'<a href="#{c["id"]}"><div class="on">{html.escape(num)}</div><div class="ot">{inline(rest)}</div>{badge}</a>')
    nav.append("</ol></nav>")
    cards.append("</div>")
    body = body.replace("</header>", "</header>" + "".join(cards), 1)
    title = html.escape(meta.get("title", "GH-300 学習ガイド"))
    doc = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="generator" content="scripts/build_html.py (source: {html.escape(src.name)})">
<title>{title}</title><style>{CSS}</style></head>
<body><div class="topbar"><b>GH-300 直前対策</b><button id="navbtn" type="button">目次</button></div>
<div class="layout">{''.join(nav)}<main>{body}
<footer>このページは正本 {html.escape(src.name)} から自動生成されています（直接編集しないでください）。</footer></main></div>
<a class="totop" href="#ch-0">▲ 上へ</a>
<script>{JS}</script></body></html>
"""
    dst.write_text(doc, encoding="utf-8")
    print(f"wrote {dst} ({len(doc):,} bytes, chapters={len(toc)}, figures={body.count('<svg')})")


if __name__ == "__main__":
    a = sys.argv[1:]
    build(Path(a[0]) if a else DEFAULT_IN, Path(a[1]) if len(a) > 1 else DEFAULT_OUT)
