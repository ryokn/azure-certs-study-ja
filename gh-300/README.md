# GH-300（GitHub Copilot）対策ガイド・練習問題パック

| ファイル | 役割 |
|---|---|
| `gh-300-study-guide.md` | **学習ガイド正本（Markdown）**。内容の修正・追記は必ずここで行う |
| `gh-300-study-guide.html` | 学習ガイド閲覧用 HTML（単一ファイル・外部依存なし・スマホ対応）。正本から自動生成 |
| `gh-300-mock-exam.html` | 共有用練習問題 HTML（10問×5セット＝全50問、単一ファイル・オフライン動作・複数選択約1/3） |
| `scripts/build_html.py` | 学習ガイド 正本 → HTML の再生成（`python3 scripts/build_html.py`） |
| `scripts/validate_html.py` | 学習ガイド HTML の検証（タグ整合・未変換 Markdown・文字化け・SVG・外部依存・アンカー） |
| `scripts/mock_exam_data.json` | 練習問題（全50問）の構造化データ |
| `scripts/build_mock_exam.py` | 練習問題 HTML の生成および自動品質検証（`python3 scripts/build_mock_exam.py`） |

一次情報: Microsoft Learn GH-300 Study Guide「Skills measured as of August 7, 2026」（参照日 2026-12-02〜12-03）。
private リポジトリのため、HTML ファイル（`gh-300-study-guide.html` / `gh-300-mock-exam.html`）は Raw / Download またはリポジトリをローカルに clone / pull してブラウザで開いてください。
`sources/`（公式ページの取得コピー）と `preview/`（検証用スクリーンショット）はリポジトリに入れません。
