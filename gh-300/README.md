# GH-300（GitHub Copilot）対策ガイド・練習問題パック

公開リポジトリの GitHub Pages から、HTML をブラウザでそのまま閲覧できます。いずれも単一ファイルで外部依存がありません。ファイルを保存したオフライン閲覧や、clone / pull したローカルファイルをブラウザで開くこともできます。

- 学習ガイド: https://ryokn.github.io/azure-certs-study-ja/gh-300/gh-300-study-guide.html
- 共有用練習問題: https://ryokn.github.io/azure-certs-study-ja/gh-300/gh-300-mock-exam.html
- 対話解説ビデオ（全9回、ずんだもん×四国めたん）: https://ryokn.github.io/azure-certs-study-ja/gh-300/videos/

| ファイル | 役割 |
|---|---|
| `gh-300-study-guide.md` | **学習ガイド正本（Markdown）**。内容の修正・追記は必ずここで行う |
| [`gh-300-study-guide.html`](https://ryokn.github.io/azure-certs-study-ja/gh-300/gh-300-study-guide.html) | 学習ガイド閲覧用 HTML（単一ファイル・外部依存なし・スマホ対応）。正本から自動生成 |
| [`gh-300-mock-exam.html`](https://ryokn.github.io/azure-certs-study-ja/gh-300/gh-300-mock-exam.html) | 共有用練習問題 HTML（10問×5セット＝全50問、単一ファイル・オフライン動作・複数選択約1/3） |
| [`videos/`](videos/) | 対話解説ビデオ（全9回、合計 約33分）。[`videos/index.html`](https://ryokn.github.io/azure-certs-study-ja/gh-300/videos/) でブラウザ再生。MP4 本体はリポジトリに含めず、GitHub Releases [gh-300-videos-v1](https://github.com/ryokn/azure-certs-study-ja/releases/tag/gh-300-videos-v1) の添付ファイルとして管理。台本とレンダリング用スクリプトは `videos/scripts/` |
| `scripts/build_html.py` | 学習ガイド 正本 → HTML の再生成（`python3 scripts/build_html.py`）。GH-300 の図解（SVG）はここで定義し、変換処理と画面は [`../tools/`](../tools/) を使う |
| `scripts/mock_exam_data.json` | 練習問題（全50問）の構造化データ |
| `scripts/build_mock_exam.py` | 練習問題 HTML の生成および自動品質検証（`python3 scripts/build_mock_exam.py`、node が必要。画面と検証は `../tools/mock_exam.py`） |

一次情報: Microsoft Learn GH-300 Study Guide「Skills measured as of August 7, 2026」（参照日 2026-12-02〜12-03）。
`sources/`（公式ページの取得コピー）と `preview/`（検証用スクリーンショット）はリポジトリに入れません。
