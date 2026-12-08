# DP-750 学習ノート

Microsoft Certified: Azure Databricks Data Engineer Associate（試験 DP-750）向けの日本語学習ノート。Microsoft Learn の 4 つのラーニングパスを、試験のスキル領域ごとに要点・比較表・コード例でまとめている。

## ブラウザで見る（GitHub Pages）

公開リポジトリの GitHub Pages から、HTML をブラウザでそのまま閲覧できます。いずれも単一ファイルで外部依存がありません。ファイルを保存したオフライン閲覧や、clone / pull したローカルファイルをブラウザで開くこともできます。

- 学習ガイド: https://ryokn.github.io/azure-certs-study-ja/dp-750/dp-750-study-guide.html
- 共有用練習問題: https://ryokn.github.io/azure-certs-study-ja/dp-750/dp-750-mock-exam.html

| ファイル | 役割 |
|---|---|
| `DP-750_1〜4_*.md` | **学習ノート正本（Markdown）**。内容の修正・追記は必ずここで行う |
| [`dp-750-study-guide.html`](https://ryokn.github.io/azure-certs-study-ja/dp-750/dp-750-study-guide.html) | 学習ガイド閲覧用 HTML（単一ファイル・外部依存なし・スマホ対応・図表入り）。正本から自動生成 |
| [`dp-750-mock-exam.html`](https://ryokn.github.io/azure-certs-study-ja/dp-750/dp-750-mock-exam.html) | 共有用練習問題 HTML（10問×5セット＝全50問、単一選択33問・複数選択17問、オフライン動作） |
| `scripts/build_html.py` | 学習ガイド 正本 → HTML の再生成（`python3 scripts/build_html.py`） |
| `scripts/mock_exam_data.json` | 練習問題（全50問）の構造化データ |
| `scripts/build_mock_exam.py` | 練習問題 HTML の生成と自動品質検証（`python3 scripts/build_mock_exam.py`、node が必要） |

学習ガイド HTML の検証は、リポジトリ直下で `python3 tools/validate_html.py dp-750/dp-750-study-guide.html` を実行します。ビルドスクリプトは、リポジトリ直下の [`tools/`](../tools/) にある共通の変換処理と画面を使います（他の試験のディレクトリには依存しません）。

## 出題範囲との照合

一次情報: Microsoft Learn DP-750 Study Guide「Skills measured as of March 11, 2026」（ページ最終更新 2026-10-28、参照日 2026-12-04）。4 領域と配点は下の「ノート一覧」のとおりです。製品ドキュメントでは、試験ガイドと異なる名称（Declarative Automation Bundles、OpenSharing など）が使われているものがあります。

## ノート一覧

| # | ノート | 試験ウェイト |
|---|---|---|
| 1 | [Azure Databricks 環境のセットアップと構成](DP-750_1_Azure_Databricks環境のセットアップと構成.md) | 15〜20% |
| 2 | [Unity Catalog オブジェクトのセキュリティ保護とガバナンス](DP-750_2_Unity_Catalogオブジェクトのセキュリティ保護とガバナンス.md) | 15〜20% |
| 3 | [データの準備と処理](DP-750_3_データの準備と処理.md) | 30〜35% |
| 4 | [データパイプラインとワークロードのデプロイと保守](DP-750_4_データパイプラインとワークロードのデプロイと保守.md) | 30〜35% |

## 主な内容

- コンピュート種別の選択、Unity Catalog のオブジェクト設計と DDL
- 権限モデル、行フィルター／列マスク、ABAC、リネージ、Delta Sharing
- 取り込み方式（Auto Loader、COPY INTO、CDC など）、SCD、データ品質の期待値
- Lakeflow Jobs、Declarative Automation Bundles による CI/CD、監視と性能チューニング

## 参考

- [DP-750 スタディガイド](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-750)

> 主要な仕様は 2026-12-04 に公式ドキュメントと照合したが、UI の細部などは一般的な仕様知識で補っている箇所がある。最新の仕様は公式ドキュメントで確認すること。
