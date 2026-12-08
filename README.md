# Azure 認定資格 学習ノート（日本語）

個別に置いていた Microsoft Azure（Microsoft Learn）認定の日本語学習教材を、試験ごとのディレクトリにまとめたリポジトリです。GitHub Certified: Agentic AI Developer（GH-600）の学習ガイドも [`gh-600/`](gh-600/) に含めています。このリポジトリは **公開** です。[GitHub Pages](https://ryokn.github.io/azure-certs-study-ja/)（`main` ブランチの `/`）から、HTML 教材をブラウザでそのまま閲覧できます。

履歴は `git subtree` で各元リポジトリから取り込んでいます。GH-300 の教材はこのリポジトリで作成しています。GH-600 は [ryokn/GH-600](https://github.com/ryokn/GH-600) の学習ガイド本文を `gh-600/` に配置して統合しています。

## ブラウザで見る（GitHub Pages）

ベース URL は https://ryokn.github.io/azure-certs-study-ja/ です。HTML がある試験は次のリンクから開けます。ファイルは単一 HTML で外部依存がないため、保存してオフラインで開くことや、clone したローカルファイルをブラウザで開くこともできます。

| 試験 | 内容 | 閲覧リンク |
|------|------|------------|
| GH-300（GitHub Copilot） | 学習ガイド | https://ryokn.github.io/azure-certs-study-ja/gh-300/gh-300-study-guide.html |
| GH-300（GitHub Copilot） | 共有用練習問題（10問×5セット、全50問） | https://ryokn.github.io/azure-certs-study-ja/gh-300/gh-300-mock-exam.html |
| GH-300（GitHub Copilot） | 対話解説ビデオ（全9回） | https://ryokn.github.io/azure-certs-study-ja/gh-300/videos/ |
| DP-750（Azure Databricks Data Engineer Associate） | 学習ガイド | https://ryokn.github.io/azure-certs-study-ja/dp-750/dp-750-study-guide.html |
| DP-750（Azure Databricks Data Engineer Associate） | 共有用練習問題（10問×5セット、全50問） | https://ryokn.github.io/azure-certs-study-ja/dp-750/dp-750-mock-exam.html |
| SC-500（Cloud and AI Security Engineer Associate） | 学習ガイド | https://ryokn.github.io/azure-certs-study-ja/sc-500/sc-500-study-guide.html |
| SC-500（Cloud and AI Security Engineer Associate） | 共有用練習問題（10問×5セット、全50問） | https://ryokn.github.io/azure-certs-study-ja/sc-500/sc-500-mock-exam.html |

AI-103、SC-100、GH-600 は Markdown の学習ノートのみで、対応する HTML はまだありません。各ディレクトリの README からノートを開いてください。GH-600 の正本は [`gh-600/GH-600_Agentic_AI_Developer_学習ガイド.md`](gh-600/GH-600_Agentic_AI_Developer_学習ガイド.md) です。

## 試験一覧

| 試験 | ディレクトリ | GitHub Pages | 元リポジトリ | 元の公開範囲 |
|------|--------------|--------------|--------------|--------------|
| GitHub Copilot（GH-300） | [`gh-300/`](gh-300/) | [学習ガイド](https://ryokn.github.io/azure-certs-study-ja/gh-300/gh-300-study-guide.html) / [練習問題](https://ryokn.github.io/azure-certs-study-ja/gh-300/gh-300-mock-exam.html) / [対話解説ビデオ](https://ryokn.github.io/azure-certs-study-ja/gh-300/videos/) | このリポジトリで作成 | — |
| Azure Databricks Data Engineer Associate（DP-750） | [`dp-750/`](dp-750/) | [学習ガイド](https://ryokn.github.io/azure-certs-study-ja/dp-750/dp-750-study-guide.html) / [練習問題](https://ryokn.github.io/azure-certs-study-ja/dp-750/dp-750-mock-exam.html) | [dp-750-study-notes](https://github.com/ryokn/dp-750-study-notes) | 公開 |
| DP-750（2026年4月版の別系統） | [`dp-750/from-dp-750/`](dp-750/from-dp-750/) | HTML なし | [dp-750](https://github.com/ryokn/dp-750) | 公開 |
| Azure AI Apps and Agents Developer Associate（AI-103） | [`ai-103/`](ai-103/) | HTML なし | [ai-103-study-notes](https://github.com/ryokn/ai-103-study-notes) | 公開 |
| Microsoft Cybersecurity Architect（SC-100） | [`sc-100/`](sc-100/) | HTML なし | [sc-100](https://github.com/ryokn/sc-100) | 公開 |
| Cloud and AI Security Engineer Associate（SC-500） | [`sc-500/`](sc-500/) | [学習ガイド](https://ryokn.github.io/azure-certs-study-ja/sc-500/sc-500-study-guide.html) / [練習問題](https://ryokn.github.io/azure-certs-study-ja/sc-500/sc-500-mock-exam.html) | このリポジトリで作成 | — |
| GitHub Certified: Agentic AI Developer（GH-600） | [`gh-600/`](gh-600/) | HTML なし（[正本 Markdown](gh-600/GH-600_Agentic_AI_Developer_学習ガイド.md)） | [GH-600](https://github.com/ryokn/GH-600) | 公開 |

## 共通ビルドツール（`tools/`）

学習ガイド HTML と練習問題 HTML の生成・検証に使う共通処理は、リポジトリ直下の [`tools/`](tools/) にあります。Python 標準ライブラリのみで動き、出力は外部依存のない単一 HTML です（練習問題の検証には node が必要）。各試験の `scripts/` には、その試験の図解・データ・文言を持つ薄いスクリプトだけを置き、試験ディレクトリ同士は参照しません。

| ファイル | 役割 |
|----------|------|
| `tools/guide.py` | Markdown → 学習ガイド HTML の変換と SVG 図解の部品 |
| `tools/guide.css` / `tools/guide.js` | 学習ガイドの見た目（Microsoft Learn 風）と、目次・チェックボックス保存の動作 |
| `tools/mock_exam.py` / `tools/mock_exam.css` | 練習問題の画面・データ検証・HTML 検証・動作スモークテスト |
| `tools/validate_html.py` | 学習ガイド HTML の検証（タグ整合・未変換 Markdown・文字化け・SVG・外部依存・アンカー） |
| `tools/release-videos.sh` | 動画を GitHub Releases の添付ファイルとして公開するコマンドを組み立てる（`<exam> <tag> <dir>`。既定はドライラン、`--execute` で実行） |

```bash
python3 gh-300/scripts/build_html.py && python3 gh-300/scripts/build_mock_exam.py
python3 dp-750/scripts/build_html.py && python3 dp-750/scripts/build_mock_exam.py
python3 sc-500/scripts/build_html.py && python3 sc-500/scripts/build_mock_exam.py
python3 tools/validate_html.py gh-300/gh-300-study-guide.html   # dp-750 / sc-500 も同様
```

## 同じ試験の扱い

DP-750 は 2 系統あり、本文の重複はほとんどないため両方残しています。

- `dp-750/` を正本とします（スキル領域別ノート。2026年12月に最新の試験ガイドと照合して更新）。
- `from-dp-750/` は 2026年4月のラーニングパス別ノートと `SPEC.md` です。同一ファイルのコピーは入れていません。

## 元リポジトリについて

統合のマージ後、上記の元リポジトリはアーカイブできます。このリポジトリ側では、マージや元リポジトリのアーカイブは行いません。

## 動画ファイルの管理

動画（MP4 など）は、どの試験でもリポジトリの Git ツリーに入れず、GitHub Releases の添付ファイルとして管理します（ルートの `.gitignore` で `*.mp4` / `*.mov` / `*.webm` を除外）。リポジトリに置くのは台本・レンダリング用スクリプト・視聴ページだけで、視聴ページは Releases の download URL を参照します。

- GH-300 の対話解説ビデオ（全9回）: [Releases gh-300-videos-v1](https://github.com/ryokn/azure-certs-study-ja/releases/tag/gh-300-videos-v1) ／ 再生ページ https://ryokn.github.io/azure-certs-study-ja/gh-300/videos/
- ルール: [`docs/skills/video-asset-management.md`](docs/skills/video-asset-management.md)
