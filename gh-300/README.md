# GH-300（GitHub Copilot）直前対策ガイド

| ファイル | 役割 |
|---|---|
| `gh-300-study-guide.md` | **正本（Markdown）**。内容の修正は必ずここで行う |
| `gh-300-study-guide.html` | 閲覧用 HTML（単一ファイル・外部依存なし・スマホ対応）。正本から自動生成 |
| `scripts/build_html.py` | 正本 → HTML の再生成（`python3 scripts/build_html.py`） |
| `scripts/validate_html.py` | 生成 HTML の検証（タグ整合・未変換 Markdown・文字化け・SVG・外部依存・アンカー） |

一次情報: Microsoft Learn GH-300 Study Guide「Skills measured as of August 7, 2026」（参照日 2026-12-02）。
private リポジトリに置く場合、HTML は Raw / Download してローカルのブラウザで開いてください。
`sources/`（公式ページの取得コピー）と `preview/`（検証用スクリーンショット）はリポジトリに入れません。
