# SC-500 学習ノート

Microsoft Certified: Cloud and AI Security Engineer Associate（試験 SC-500: Implementing End-to-End Security Controls for Cloud and AI Workloads）向けの日本語学習ノート。AZ-500 の後継にあたり、Azure のセキュリティ全般に加えて、AI ワークロードと Microsoft Security Copilot が出題範囲に入っている。公式の出題項目を 4 つのスキル領域ごとに、要点・比較表・図・ひっかけ注意でまとめている。

## ブラウザで見る（GitHub Pages）

公開リポジトリの GitHub Pages から、HTML をブラウザでそのまま閲覧できます。いずれも単一ファイルで外部依存がありません。ファイルを保存したオフライン閲覧や、clone / pull したローカルファイルをブラウザで開くこともできます。

- 学習ガイド: https://ryokn.github.io/azure-certs-study-ja/sc-500/sc-500-study-guide.html
- 共有用練習問題: https://ryokn.github.io/azure-certs-study-ja/sc-500/sc-500-mock-exam.html

> GitHub Pages のリンクは、このブランチがマージされて公開されるまで開けません。

| ファイル | 役割 |
|---|---|
| `SC-500_1〜4_*.md` | **学習ノート正本（Markdown）**。内容の修正・追記は必ずここで行う |
| [`sc-500-study-guide.html`](https://ryokn.github.io/azure-certs-study-ja/sc-500/sc-500-study-guide.html) | 学習ガイド閲覧用 HTML（単一ファイル・外部依存なし・スマホ対応・図表入り）。正本から自動生成 |
| [`sc-500-mock-exam.html`](https://ryokn.github.io/azure-certs-study-ja/sc-500/sc-500-mock-exam.html) | 共有用練習問題 HTML（10問×5セット＝全50問、単一選択34問・複数選択16問、オフライン動作） |
| `scripts/build_html.py` | 学習ガイド 正本 → HTML の再生成（`python3 sc-500/scripts/build_html.py`） |
| `scripts/mock_exam_data.json` | 練習問題（全50問）の構造化データ。**全選択肢に解説つき** |
| `scripts/build_mock_exam.py` | 練習問題 HTML の生成と自動品質検証（`python3 sc-500/scripts/build_mock_exam.py`、node が必要） |

学習ガイド HTML の検証は、リポジトリ直下で `python3 tools/validate_html.py sc-500/sc-500-study-guide.html` を実行します。ビルドスクリプトは、リポジトリ直下の [`tools/`](../tools/) にある共通の変換処理と画面を使います（他の試験のディレクトリには依存しません）。練習問題は HTML と JSON にのみ収録し、Markdown のノートには載せていません。

## 出題範囲との照合

一次情報: Microsoft Learn SC-500 Study Guide（参照日 2026-12-08）。ページに「Skills measured as of …」の日付表記は見当たらず、ページのメタ情報上の最終更新は 2026-11-30 でした。公式の 4 領域・全サブスキル・全箇条書きを、各ノートの見出しに 1 対 1 で対応させています。配点と対応するノートは次のとおりです。

| 公式のサブスキル | 対応するノートの節 |
|---|---|
| Secure access to resources by using Microsoft Entra ID | ノート 1 の 1-1〜1-6 |
| Secure secrets and keys by using Azure Key Vault | ノート 1 の 2-1〜2-5 |
| Implement governance to enforce security and regulatory compliance | ノート 1 の 3-1〜3-7 |
| Implement security for storage accounts | ノート 2 の 1-1〜1-5 |
| Implement security for databases | ノート 2 の 2-1〜2-3 |
| Implement security for Azure network services | ノート 2 の 3-1〜3-8 |
| Implement security for AI | ノート 3 の 1-1〜1-8 |
| Implement security for servers and virtual machines (VMs) | ノート 3 の 2-1〜2-8 |
| Implement security for application platform services | ノート 3 の 3-1〜3-9 |
| Manage security posture by using Defender for Cloud | ノート 4 の 1-1〜1-6 |
| Implement activity and event collection in Microsoft Sentinel | ノート 4 の 2-1〜2-10 |
| Implement Microsoft Security Copilot | ノート 4 の 3-1〜3-4 |

AI 関連の機能（Entra Agent ID、Copilot Studio のリアルタイム保護、Foundry のガードレール、Microsoft 365 管理センターのエージェント管理）はプレビューや名称の変更が多く、画面の細部とライセンスは公式ドキュメントでの再確認が必要です。

## ノート一覧

| # | ノート | 試験ウェイト |
|---|---|---|
| 1 | [ID・アクセス・ガバナンスの管理](SC-500_1_IDアクセスとガバナンスの管理.md) | 20〜25% |
| 2 | [ストレージ・データベース・ネットワークの保護](SC-500_2_ストレージとデータベースとネットワークの保護.md) | 25〜30% |
| 3 | [コンピュートと AI のセキュリティ](SC-500_3_コンピュートとAIのセキュリティ.md) | 20〜25% |
| 4 | [セキュリティ態勢の管理と監視](SC-500_4_セキュリティ態勢の管理と監視.md) | 20〜25% |

## 主な内容

- PIM、条件付きアクセス、認証方法、アプリの ID と同意、マネージド ID、Key Vault、Azure Policy、RBAC、ロック、バックアップ保護、IaC
- ストレージ（SAS・ファイアウォール・Defender）、Azure SQL（TDE・Always Encrypted・監査）、NSG／AVNM／Firewall／VPN／Private Access／Private Link
- AI のセキュリティ（過剰共有、Entra Agent ID、AI Gateway、ガードレール）、VM（暗号化・Bastion・JIT・Arc・Defender for Servers）、コンテナーと PaaS、WAF、API Management
- Defender CSPM とマルチクラウド接続、Sentinel のデータ収集と自動化、Security Copilot のワークスペース・ロール・プラグイン・エージェント

## 練習問題の構成

- 10 問 × 5 セット＝全 50 問（単一選択 34 問、複数選択 16 問。複数選択は設問末尾に「（N つ選択）」を明記）
- ドメイン配分は全体で D1=12／D2=15／D3=12／D4=11 問（24%／30%／24%／22%）で、公式配点の範囲内です。10 問のセットでは 4 領域すべてを同時に配点の範囲に収める整数の組み合わせがないため、各セットは 1 つの領域だけが 3 問になります

## 参考

- [SC-500 スタディガイド](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-500)

> 主要な仕様は 2026-12-08 に公式スタディガイドと照合し、各製品の内容は公式ドキュメントの検索結果と一般的な仕様知識で補っている。UI の細部、SKU ごとの機能、ライセンス、プレビュー機能は変わりやすいため、最新の仕様は公式ドキュメントで確認すること。
