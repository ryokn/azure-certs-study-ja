# GH-600: GitHub Certified: Agentic AI Developer 学習ガイド

> **対象資格**: GitHub Certified: Agentic AI Developer
> **試験コード**: GH-600（Developing in Agentic AI Systems）
> **レベル**: 中級（Intermediate）
> **試験形式**: 選択式・シナリオ問題・ドラッグ&ドロップ、約40〜60問、120分（言語オプションで+30分）
> **合格基準**: スケールドスコア 700/1000 以上
> **提供元**: GitHub（Microsoft Learn 上で試験提供・スタディガイド公開）
> **元認定ページ**: [Microsoft Learn](https://learn.microsoft.com/ja-jp/credentials/certifications/agentic-ai-developer/?practice-assessment-type=certification)

---

## 資格の概要

GH-600 は、開発者・DevOps エンジニア・プラットフォームエンジニア・テクニカルプロダクトマネージャーが、**ソフトウェア開発ライフサイクル（SDLC: Software Development Life Cycle）の中で AI エージェントを運用・監督・統合する能力**を測定する、GitHub 発の役割ベース認定資格である。単なる「AI エージェントの使い方」ではなく、GitHub をシステムオブレコード（system of record）として、エージェントの計画・実行・評価・複数エージェント間の調整・ガバナンスまでを一気通貫で扱えるかどうかが問われる。

対応する公式トレーニングコースは **GH-600T00-A: Developing in Agentic AI Systems** であり、Microsoft Learn 上に無料の自己学習用ラーニングパス（Part 1・Part 2）としても公開されている。

### 前提条件

- ソフトウェア開発ライフサイクル（計画・実装・検証・デプロイ）の一般的な理解
- GitHub のコアワークフロー（Issue → ブランチ → プルリクエスト → チェック → レビュー → マージ）の実務経験
- GitHub Copilot（Chat / Agent Mode / Coding Agent / CLI）を用いたコーディング支援の利用経験
- リポジトリガバナンスの基礎知識（必須レビュー、CODEOWNERS、ブランチ保護など）

### 対象者

- GitHub Copilot のエージェント機能（Agent Mode、Coding Agent、Copilot CLI）を業務で活用する開発者
- チームや組織で AI エージェント運用のガバナンス・ガードレールを設計する DevOps／プラットフォームエンジニア
- 複数エージェントによる自動化ワークフローを SDLC に組み込むテクニカルリード

---

## ラーニングパス構成

GH-600 の学習コンテンツは、Microsoft Learn 上で **2 つのラーニングパス（合計 6 モジュール）** に分かれて提供されている。各モジュールは試験の 6 ドメインとほぼ 1 対 1 で対応する。

| Part | ラーニングパス | 対応モジュール | 対応する試験ドメイン |
|---|---|---|---|
| Part 1 of 2 | [Developing in Agentic AI Systems Part 1 of 2](https://learn.microsoft.com/training/paths/gh-developing-agentic-systems-1) | 1. Foundations of Agentic AI in GitHub | 導入（全ドメイン共通の基礎） |
| Part 1 of 2 | 同上 | 2. Designing Agent Architecture and SDLC Integration | ドメイン1: エージェントアーキテクチャとSDLCプロセスの準備 |
| Part 1 of 2 | 同上 | 3. Tooling, MCP, and Agent Execution Environments | ドメイン2: ツール使用と環境相互作用の実装 |
| Part 2 of 2 | [Developing in Agentic AI Systems Part 2 of 2](https://learn.microsoft.com/training/paths/github-agentic-systems-part-two/github-agentic-systems-part-two) | 4. Memory, State, and Evaluation | ドメイン3: メモリ、状態、実行の管理／ドメイン4: 評価、エラー分析、チューニング |
| Part 2 of 2 | 同上 | 5. Multi-Agent Systems and Orchestration | ドメイン5: マルチエージェント調整の実装 |
| Part 2 of 2 | 同上 | 6. Governance, Guardrails, and Operations | ドメイン6: ガードレールと説明責任の実装 |

### 試験ドメインと出題比率

| # | ドメイン | 出題比率 |
|---|---|---|
| 1 | エージェント・アーキテクチャと SDLC プロセスの準備 | 15〜20% |
| 2 | **ツール使用と環境相互作用の実装** | **20〜25%（最重点）** |
| 3 | メモリ、状態、実行の管理 | 10〜15% |
| 4 | 評価、エラー分析、チューニングの実施 | 15〜20% |
| 5 | マルチエージェント調整の実装 | 15〜20% |
| 6 | ガードレールと説明責任の実装 | 10〜15% |

> ドメイン2・4・5 だけで出題の約50〜65%を占める。特にドメイン2（ツール・MCP・環境）は最大配点であり、優先的に学習すべき領域である。

---

## モジュール0: Foundations of Agentic AI in GitHub

### 学習目標

- 「AI エージェント」と「拡張された LLM（augmented LLM）」の違いを説明できる
- Plan → Act → Learn（計画・実行・改善）のエージェント基本ループを理解する
- AI コーディングエージェントが GitHub のワークフロー内でどのように開発者の役割を変えるかを説明できる

### 0-1. エージェントとは何か

**拡張された LLM（augmented LLM）** とは、コンテキスト（プロジェクトのコードファイル）、ツール（コマンド実行やテスト実行の能力）、メモリ（会話履歴）に接続された言語モデルを指す。これに対して **エージェント（agent）** とは、要求を達成するために自律的に複数のツールを使い分ける、より自律性の高いシステムを指す。GitHub Copilot の Chat モードは前者に近く、Agent Mode や Coding Agent は後者に近い。

この違いは試験で頻出する。「Copilot Chat で十分なケース」と「Agent Mode／Coding Agent を使うべきケース」を判断できることが、ドメイン1のタスク適性判定に直結する。

### 0-2. Plan・Act・Learn ループ

エージェントは単に要求に応答するのではなく、以下のループを回しながら目標に向かって作業する。

```
[計画] タスクを分解し、実行計画を立てる
   ↓
[実行] コード変更・テスト実行・コマンド実行などのアクションを取る
   ↓
[検証/学習] 結果を評価し、失敗していれば計画を修正して再試行する
   ↓
（必要に応じて計画に戻る）
```

このループにおいて、**開発者の役割はコードを書く人から、エージェントを導き・レビューし・検証する人へと変化する**。これはドメイン1・4・6を貫く思想的な前提であり、試験全体を通じて繰り返し問われる。

> 📎 実装レベルの詳細は[付録「ドメイン0・1」](#ドメイン0導入ドメイン1-アーキテクチャと-sdlc)から VS Code 公式ドキュメントへたどれる。

---

## モジュール1: Designing Agent Architecture and SDLC Integration（ドメイン1: 15〜20%）

### 学習目標

- エージェントに適したタスクを判定できる
- 計画・推論・実行の境界を分離した設計ができる
- プルリクエストベースのガバナンスを実装できる
- GitHub ネイティブな成果物・監査証跡を設計できる

### 1-1. タスク適性の判定

すべてのタスクがエージェントに向いているわけではない。エージェント導入の判断基準は次の3点に集約される。

| 判定基準 | 説明 |
|---|---|
| **入出力が明確か** | 何を渡し、何が返ってくれば成功かが定義できるか |
| **スコープ可能か** | タスクの範囲（ファイル・ディレクトリ・リポジトリ）を限定できるか |
| **レビュー可能か** | 成果物（差分・レポート）を人間が検証できる形で出力できるか |

これら3条件を満たさないタスク（要件があいまい、影響範囲が無制限、検証不能な副作用を伴う）は、エージェントの自律実行に向かない。

### 1-2. 計画・推論・実行の分離

信頼性の高いエージェントアーキテクチャでは、**計画（Plan）フェーズと実行（Act）フェーズを明確に分離**する。

- 計画フェーズでは、構造化された出力（タスクリスト、変更予定ファイル、想定リスク）を生成する
- 実行前に、この計画をレビュー・検証するステップを挟む
- 未認可のアクション（計画にないファイルの変更、想定外のコマンド実行）を防止する仕組みを設ける

この分離により、「エージェントが何をしようとしているか」を実行前に人間やCIが確認できるようになり、暴走を防止できる。

### 1-3. 自律レベル（Autonomy Levels）

GH-600 において自律レベルという概念は、ドメイン1・6を横断する中核概念である。エージェントに与える権限は、タスクのリスクに応じて段階的に設定する。

| レベル | 名称 | 説明 | 承認方式 |
|---|---|---|---|
| 1 | **Advisory（助言）** | エージェントは提案のみ、実行は人間が行う | 承認不要（読み取り専用） |
| 2 | **Gated（ゲート制御）** | エージェントはアクションごとに承認を得てから実行する | アクション単位の承認 |
| 3 | **Scoped（範囲限定）** | 定義された範囲内でエージェントが自律的に実行する | カテゴリ単位の承認・ガードレール |
| 4 | **Autonomous（完全自律）** | エージェントが独立して実行し、事後レビューで統制する | 事後監査（Audit trail） |

**設計判断の要点**: 自律レベルが高くなるほど、それを支える統制（権限設計、必須レビュー、スキャン、Rulesets、フック、ログ）が不可欠になる。保護対象パスや本番環境に影響する変更は、未レビューのままレベル4（完全自律）で実行させてはならない。

### 1-4. GitHub ネイティブなガバナンスの実装

- **PR ベースのガバナンス**: テンプレート、必須チェック、CODEOWNERS、Rulesets、Environments を組み合わせて、エージェントが作成する変更に人間のレビューを強制する
- **成果物生成**: レポート・差分・分析結果を Issue コメントや PR 説明として構造化して出力し、後から追跡できるようにする
- **構造化ログとトレーサビリティ**: 実行ID、決定ログ、使用ツール一覧などをコミットメッセージや PR 本文に記録し、コンプライアンス監査証跡を残す
- **信頼できる出力・トリガー・コンテキストの設計**: ワークフロー間でのクロスジョブハンドオフを、`$GITHUB_OUTPUT` や成果物（artifact）を用いて設計する

### まとめ表: タスク適性とガバナンスの対応

| 観点 | 低リスクタスク | 高リスクタスク |
|---|---|---|
| 自律レベル | Scoped 〜 Autonomous | Advisory 〜 Gated |
| レビュー要件 | 事後レビュー可 | 事前承認必須 |
| 対象範囲 | 限定的なディレクトリ・非本番パス | 保護ブランチ・シークレット・本番設定 |

> 📎 実装レベルの詳細は[付録「ドメイン0・1」](#ドメイン0導入ドメイン1-アーキテクチャと-sdlc)から VS Code 公式ドキュメントへたどれる（Agent Harnesses、Plan Work、Automations、Artifacts など）。

---

## モジュール2: Tooling, MCP, and Agent Execution Environments（ドメイン2: 20〜25%・最重点）

### 学習目標

- エージェントにツールを安全に設定・権限付与できる
- MCP（Model Context Protocol）サーバーを構成・統合できる
- カスタムエージェント（`.agent.md`）を定義できる
- Copilot CLI／クラウドエージェント実行環境をセットアップできる

### 2-1. ツールの分類と選定基準

| カテゴリ | 例 | 用途 |
|---|---|---|
| 読み取りツール | `grep`, `view`, `git log` | コード探索・調査 |
| 書き込みツール | `edit`, `create` | ファイル変更 |
| 実行ツール | `bash`, GitHub Actions | コマンド実行・CI |
| 通信ツール | HTTP クライアント | 外部 API 呼び出し |
| バージョン管理ツール | `git`, `gh` CLI | ブランチ・PR 操作 |

ツール選定は **最小権限の原則（least privilege）** に基づいて行う。エージェントの役割（読み取り専用のレビュアーか、コードを書くワーカーか）に応じて、付与するツールを最小限に絞る。例えば読み取り専用エージェントには `["grep", "glob", "view"]` のみを付与し、`edit` や `bash` は与えない。

### 2-2. カスタムエージェントの定義

GitHub Copilot のカスタムエージェントは、Markdown フロントマター形式のファイルで定義する。

- **`.github/agents/*.agent.md`**: 個別のエージェントプロファイル（役割・利用ツール・振る舞い）を定義するファイル
- **`.github/copilot-instructions.md`**: リポジトリ全体に適用される共通指示
- **`.github/instructions/`**: パス（ディレクトリ・ファイルパターン）別の指示ファイル群
- 必須フィールドは **`description`**（エージェントの目的を明示するため）
- **`tools`** リストでツールへのアクセスを最小権限の原則に基づいて制御する

これにより、「レビュー専用エージェント」「テスト作成専用エージェント」のように役割分担された専門エージェントを設計できる。

### 2-3. MCP（Model Context Protocol）の統合

MCP は、AI エージェントが外部ツール・データソース・サービスと一貫したインターフェースで対話するための標準プロトコルである。エージェントと外部システムの「橋渡し役」と考えるとよい。

#### サーバー種別

| 種別 | 説明 |
|---|---|
| **stdio (local)** | ローカルプロセスとして起動するMCPサーバー |
| **HTTP / SSE (remote)** | リモートサーバーに対してHTTPやServer-Sent Eventsで接続 |
| **GitHub Remote** | GitHubがホスト・管理するリモートMCPサーバー |

#### 設定ファイルの形式差に注意

試験で頻出する落とし穴のひとつが、**設定形式のキー名の違い**である。

- YAML 設定（例: `copilot-instructions` 系）では **`mcp-servers`**（ハイフン区切り）
- JSON 設定（例: `.github/copilot/mcp.json`）では **`mcpServers`**（キャメルケース）

```jsonc
// .github/copilot/mcp.json の例
{
  "mcpServers": {
    "postgres": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-postgres"],
      "env": { "DATABASE_URL": "..." }
    }
  }
}
```

- `type` フィールドで `local` / `http` / `sse` を判定する
- リモート MCP サーバーへの認証は `headers` や `env` を通じて設定する
- **`mcpAllowList` / `mcpDenyList`（許可リスト・拒否リスト）** で、利用可能な MCP サーバーやレジストリを制御し、未承認のサーバーへの接続を防止する

### 2-4. Copilot CLI と非対話実行

CI/CD やクラウドエージェントで Copilot を非対話的に動かすためのオプションを理解しておく必要がある。

| コマンド／オプション | 用途 |
|---|---|
| `copilot -p "<prompt>"` | プロンプトを渡して非対話的に実行 |
| `--agent=NAME` | 特定のカスタムエージェントを指定して実行 |
| `--no-ask-user` | CI 実行中に対話的な確認を発生させない |
| `/delegate` | タスクをクラウドエージェント（Coding Agent）に委譲する |
| `/fleet` | タスクを複数の並列サブエージェントに分解して実行する |

### 2-5. クラウドエージェント実行環境のセットアップ

クラウド上で GitHub Copilot Coding Agent 等を動かす際は、事前に実行環境を準備するワークフローを定義する必要がある。

```yaml
# .github/workflows/copilot-setup-steps.yml
name: Copilot setup steps
on: workflow_dispatch
jobs:
  copilot-setup-steps:      # ジョブ名は "copilot-setup-steps" で固定必須
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm ci
```

- ファイル名・ジョブ名 **`copilot-setup-steps`** は仕様上固定されており、これに従わないとクラウドエージェントの環境準備ステップとして認識されない
- 依存関係のインストールやビルド前準備をここで完結させておくことで、エージェントの実行がタイムアウトやセットアップ失敗で止まらないようにする

### 2-6. ブランチ・リポジトリスコープとエラー分類

- **ブランチスコープ**: エージェントの作業ブランチをパターン（例: `agent/*`）で限定する
- **リポジトリスコープ**: エージェントがアクセス可能なリポジトリ範囲を限定する
- **エラー分類**: 一時的（transient）・回復可能（recoverable）・重大（critical）の3分類に基づき、リトライ戦略（エクスポネンシャルバックオフ）やロールバック戦略を切り替える
- **エスカレーション階層**: エージェント自動リトライ → 明確化要求 → チーム通知 → 人間による手動オーバーライド、という段階的なエスカレーションを設計する

### 2-7. トレーサビリティの確保

コミットメタデータに、エージェントの実行証跡を残す設計がベストプラクティスとされる。

```
Agent: code-reviewer-agent
Task-ID: TASK-4821
Plan-SHA: 9f2a1c3
Tools-Used: view, edit, bash
Execution-Time: 42s
Tokens-Used: 18320
```

### 重要な比較: Service 系選択に相当する試験の定番比較

| 比較軸 | ローカル(stdio) MCP | リモート(HTTP/SSE) MCP | GitHub Remote MCP |
|---|---|---|---|
| 実行場所 | エージェント実行ホスト上のプロセス | 外部サーバー | GitHub管理基盤 |
| 認証 | 環境変数（ローカル資格情報） | headers/env によるトークン | GitHubのアクセス制御に統合 |
| 管理負担 | 利用者側で運用 | 利用者側で運用 | GitHub側が運用・管理 |
| 主な用途 | ローカルDB・ファイルシステム連携 | サードパーティSaaS連携 | GitHub API・Issue/PR操作 |

> 📎 実装レベルの詳細は[付録「ドメイン2」](#ドメイン2-ツール使用と環境相互作用最重点)から VS Code 公式ドキュメントへたどれる（Custom Agents、MCP、Hooks、Tool Sets、Remote Agent Sessions など）。

---

## モジュール3: Memory, State, and Evaluation（ドメイン3: 10〜15%／ドメイン4: 15〜20%）

### 学習目標

- 短期コンテキストと永続的な状態を区別して設計できる
- チェックポイントとコンテキストドリフト対策を実装できる
- 定量的・定性的な評価シグナルを設定できる
- 失敗分析プロセスを実行し、適切なチューニングを選択できる

### 3-1. メモリ戦略（ドメイン3）

エージェントのメモリは3種類に分類される。

| 種類 | スコープ | 用途 |
|---|---|---|
| **短期メモリ** | 単一セッション内の会話・実行コンテキスト | 直近のやりとりを踏まえた応答 |
| **長期メモリ** | リポジトリ／ユーザー単位で永続化 | 過去の意思決定・スタイルの継続的な参照 |
| **外部メモリ** | PR・Issue・ワークフロー成果物など GitHub 上の永続オブジェクト | セッションをまたいだ耐久的な状態共有 |

- **TTL（Time-to-Live）** と有効期限ルールを設定し、古くなったメモリを失効させる
- **LRU（Least Recently Used）** など、削除メカニズムによりメモリサイズを制御する

### 3-2. セッション永続化の実装詳細

Copilot CLI／SDK のセッション状態は、ローカルでは次のように管理される。

- `~/.copilot/` 配下にセッション関連ファイルが格納される
- `~/.copilot/session-state/<id>/events.jsonl` にセッションのイベント履歴が永続化される
- `--resume` フラグとセッションIDの組み合わせで、中断したセッションを再開できる
- `COPILOT_HOME` 環境変数で設定ディレクトリの場所を変更できる

しかし、**CIやクラウドエージェント環境ではローカルのセッション状態は永続化されない**ことが多いため、耐久性が必要な状態は GitHub 側のオブジェクト（PR 本文、Issue コメント、ワークフロー成果物、ログ）に落とし込む設計が推奨される。

```
$GITHUB_OUTPUT       # ジョブ間でのステップ出力の受け渡し
$GITHUB_STEP_SUMMARY # 人間が読みやすい実行サマリーの出力
```

### 3-3. チェックポイントとコンテキストドリフト

- **チェックポイントの作成・検証・再開**: 長時間実行タスクを安全に中断・再開できるよう、進行状況を定期的に保存する
- **コンテキストドリフトの検出**: エージェントが参照している指示・メモリ・ブランチ状態が、実際の最新状態とズレていないかを確認する
- **ドリフトの主な原因**: 古い指示ファイルの参照、期限切れメモリの利用、並行編集による競合
- **共有リソースのロックと重複作業防止**: 複数エージェントや複数実行が同じリソースに対して競合しないよう調整する

### 3-4. 評価シグナルの設計（ドメイン4）

| 種別 | 例 |
|---|---|
| **定量的シグナル** | テストパス率、コードカバレッジ、セキュリティスキャン結果 |
| **定性的シグナル** | 人間によるレビューフィードバック、コード品質の主観評価 |

評価の前提として、**機能的・運用上・コンプライアンス上**という3つの観点から成功基準を事前に定義しておく必要がある。

### 3-5. 自動スキャンツールとの統合

- **CodeQL**: コードスキャンによる脆弱性検出
- **Dependabot / Dependency review**: 依存関係のリスク検出
- **SonarQube 等**: コード品質分析
- 結果は **SARIF（Static Analysis Results Interchange Format）** 形式でレポートされることが多く、この形式を扱えることが前提知識となる

### 3-6. 失敗分析とチューニング

失敗分析は次のプロセスで行う。

```
① 証拠収集（ログ・スキャン結果・チェック結果・成果物）
   ↓
② 分類（推論エラー／ツール誤用／コンテキスト問題／環境問題）
   ↓
③ 根本原因の特定
   ↓
④ 対応策（チューニング）の決定
```

**チューニングが必要なシグナルの見極め**が試験のポイントである。

| 症状 | 適切なチューニング対象 |
|---|---|
| スタイル違反・慣例無視が繰り返される | 指示（instructions）の更新 |
| ツール能力不足・過剰アクセス・外部ツールの誤選択 | ツール構成の調整 |
| 依存関係のインストール失敗・ランナーOSの不適合 | セットアップ／実行環境の修正 |
| 検証不足・成果物の消失・競合・承認タイミングの不備 | ワークフロー構成の調整 |

- **成果物（artifact）のアップロード／ダウンロード設定**: `name`, `path`, `retention-days`, `if-no-files-found` などのオプションを適切に設定する
- **監査ログの活用**: `artifact.destroy` のような監査イベントを検索し、誰が（actor）いつ（created_at）成果物を削除したかを特定できる

> 📎 実装レベルの詳細は[付録「ドメイン3」](#ドメイン3-メモリ状態実行の管理)・[「ドメイン4」](#ドメイン4-評価エラー分析チューニング)から VS Code 公式ドキュメントへたどれる（Memory、Sessions、Get an Agent Back on Track、Monitoring など）。

---

## モジュール4: Multi-Agent Systems and Orchestration（ドメイン5: 15〜20%）

### 学習目標

- 複数エージェント導入が適切かどうかを判定できる
- 調整パターン（順序型・並列型・階層型・メッシュ型）を使い分けられる
- GitHub Actions を用いてマルチエージェントを安全に並列実行できる
- エージェント間の競合検出・復旧戦略を設計できる

### 4-1. マルチエージェント調整パターン

| パターン | 説明 | 適した場面 |
|---|---|---|
| **順序型（Sequential / Pipeline）** | plan → implement → review → consolidate のようにタスクを直列に連携 | 明確な工程順序があるタスク |
| **並列型（Parallel）** | 独立したサブタスクを同時に処理 | 相互依存のない複数作業の高速化 |
| **階層型（Hierarchical）** | Coordinator（調整役）が複数の Worker エージェントを統括する決定ツリー構造 | 大規模タスクの分割統治 |
| **メッシュ型（Mesh）** | エージェント同士が複雑に相互作用する構造 | 高度な協調が必要な複雑タスク |

代表的な実装パターンとして、**Coordinator/Worker パターン**（調整役が作業を割り振る）と **Reviewer/Verifier パターン**（別エージェントが成果物を検証する）がある。

### 4-2. GitHub Actions によるマルチエージェント実行

```yaml
jobs:
  review:
    strategy:
      matrix:
        agent: [reviewer, auditor]
      fail-fast: false      # 一部のエージェントが失敗しても全体を止めない
    steps:
      - run: copilot -p "Review as ${{ matrix.agent }}" --no-ask-user
```

- **`strategy.matrix`** で複数エージェントを並行実行するジョブを定義する
- **`fail-fast: false`** を指定することで、1つのエージェントが失敗しても他のエージェントの完了を待つ（全Matrix完了を強制する）
- **`jobs.<id>.needs`** で、エージェント間の依存関係（順序制御）を宣言する

### 4-3. 並行実行制御と競合回避

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.head_ref || github.run_id }}
  cancel-in-progress: true
```

- **`concurrency.group`** をワークフロー単位で指定し、同一ブランチ・同一ワークフローの重複実行を制御する
- **`cancel-in-progress: true`**: 新しい実行が始まったら古い実行をキャンセルする
- **`queue: max`**: 実行を順序どおりにキューイングする（`cancel-in-progress` とは併用不可）

その他の競合回避策として、**ファイル所有権の分離**（各エージェントが担当するファイル範囲を重複させない）や、同一PRブランチへの複数コミット時の競合防止策がある。

### 4-4. 成果物によるハンドオフ

```yaml
- uses: actions/upload-artifact@v4
  with:
    name: plan-artifact
    path: plan.md
```

- **`actions/upload-artifact`** と **`actions/download-artifact`** を使い、エージェント間で成果物（`plan.md`, `review.md`, `audit.md` など）を受け渡す
- **`$GITHUB_STEP_SUMMARY`** で、人間が読みやすい形式の実行サマリーを出力する

### 4-5. エージェント健全性の監視と復旧

| チェック項目 | 内容 |
|---|---|
| エージェント健全性チェック | 実行状態・応答性・エラー率の監視 |
| ワークフロー低下の検出 | 停止（stall）・コンフリクト・デッドロックの検出 |
| 復旧戦略 | 再開（resume）・コンフリクト解決・ロールバックの選択 |

- **コンフリクト検出**: 重複した変更、矛盾する推奨事項をエージェント間で検出する
- **チェックポイントからの再開**: 障害発生時に最後の正常なチェックポイントから作業を再開する
- **エージェントの追加・廃止管理**: ワークフローへのエージェントの追加・削除に伴う更新の検証
- **エージェント決定アーティファクトとハンドオフログ**: どのエージェントが何を決定し、次にどう引き継いだかを記録し、調整レポート（タイムライン・決定・解決内容）として残す

> 📎 実装レベルの詳細は[付録「ドメイン5」](#ドメイン5-マルチエージェント調整)から VS Code 公式ドキュメントへたどれる（Subagents、Delegate Two Tasks、Agents Window など）。

---

## モジュール5: Governance, Guardrails, and Operations（ドメイン6: 10〜15%）

### 学習目標

- リスクベースでエージェントの自律性を分類できる
- GitHub ネイティブなガードレール機構を実装できる
- Human-in-the-loop（人間参加型）ワークフローを設計できる
- 監査ログを用いて説明責任を果たせる

### 5-1. ガードレールの3分類

| 分類 | 説明 | 例 |
|---|---|---|
| **予防的（Preventive）** | 問題の発生自体を防ぐ | ブランチ保護、Rulesets、権限制限 |
| **検出的（Detective）** | 発生した問題を検知する | Secret scanning、CodeQL、監査ログ |
| **是正的（Corrective）** | 発生した問題を修正する | ロールバック、権限の即時取り消し |

### 5-2. リスクベースの自律性分類

自律性の割り当ては、**影響（Impact）・範囲（Scope）・可逆性（Reversibility）** の3軸で評価するリスク評価フレームワークに基づく。ガードレールの種類は、ポリシー・スコープ・パーミッション・時間（タイミング制約）の4種に分類され、違反時の対応（ブロック／警告／エスカレーション）を事前に決定しておく。

### 5-3. GitHub ネイティブな制御平面

| 機構 | 役割 |
|---|---|
| **ブランチ保護ルール／Rulesets** | 強制マージ制御、必須レビュー、必須チェックの強制 |
| **MCP allowlist / registry 制御** | 承認されたMCPサーバーのみ利用を許可 |
| **Firewall egress allowlist** | エージェントが外部通信できる宛先を制限 |
| **CodeQL / Code scanning** | 脆弱性の自動検出 |
| **Secret scanning / push protection** | シークレット漏洩の防止 |
| **Dependency review** | 依存関係リスクの検出 |
| **Environment required reviewer** | デプロイ承認の強制 |

### 5-4. フック（Hooks）による権限チェック

エージェントの実行前後にカスタムロジックを差し込む仕組みとして、フックが用意されている。

- **SDK フック**: `onPreToolUse` / `onPostToolUse`
- **CLI／クラウド フック**: `preToolUse` / `postToolUse`（`.github/hooks/*.json` で定義）
- **`matcher`**: 正規表現で対象ツール名をフィルタし、条件付きでフックを発火させる
- **`permissionDecision`**: `"allow"` / `"deny"` / `"ask"` のいずれかでアクションの可否を制御する

```jsonc
// .github/hooks/block-prod-deploy.json の例
{
  "matcher": "deploy.*prod.*",
  "hook": "preToolUse",
  "permissionDecision": "ask"
}
```

**CLI の対話型権限フロー（`permissionRequest`）と、クラウド環境の非対話処理との違い**は試験で問われやすい。クラウド上のエージェント（`/workspace` で動作）は人間に即座に確認できないため、`ask` は事前定義された承認ワークフロー（Environment の required reviewer 等）に委譲される。

### 5-5. 最小権限とスコープ制御

- **最小権限ツール設定**: レビュー専用エージェントには `read` / `search` のみを与え、`edit` は与えない
- **承認レベルの設定**: 標準・昇格（elevated）・セキュリティの3段階などで分離する
- **リソースパターンマッチングと制約検証**: エージェントがアクセスできるリソースをパターンで限定し、逸脱を検証する

### 5-6. 説明責任（Accountability）と監査

| 記録対象 | 参照先 |
|---|---|
| 実行追跡 | PR タイムライン |
| ワークフロー承認 | "Approve and run workflows" プロンプト |
| 行動証跡 | Session logs |
| 管理・セキュリティイベント | Audit log events（actor、created_at を含む） |

- **停止（stalled）したエージェントの回復**: 担当解除（unassign）／再割り当て（reassign）／ワークフロー承認の実施
- **`@copilot` コメントによる再促進**: PR コメントでエージェントに再度作業を促す
- **"View session" リンク**: セッション状態を人間が確認するための導線

> 📎 実装レベルの詳細は[付録「ドメイン6」](#ドメイン6-ガードレールと説明責任)から VS Code 公式ドキュメントへたどれる（Approvals & Permissions、AI Security、Hooks、Hooks Reference など）。

---

## まとめ: 試験全体の重要ポイント

### ドメインと主要ソリューションの対応

| ドメイン | 主要なソリューション・機構 |
|---|---|
| 1. アーキテクチャ・SDLC | 自律レベル（Advisory/Gated/Scoped/Autonomous）、PRベースガバナンス、構造化ログ |
| 2. ツール・MCP・環境 | `.agent.md`、`mcp.json`（`mcpServers`）、`copilot-setup-steps.yml`、allow/deny list |
| 3. メモリ・状態・実行 | `~/.copilot/session-state/`、`--resume`、GitHub成果物による耐久状態、ドリフト検出 |
| 4. 評価・エラー分析・チューニング | CodeQL/SARIF、失敗分析4ステップ、指示/ツール/環境/ワークフローの調整判断 |
| 5. マルチエージェント調整 | Matrix実行、`needs`、`concurrency.group`、成果物ハンドオフ |
| 6. ガードレール・説明責任 | フック（`preToolUse`/`postToolUse`）、Rulesets、監査ログ、Human-in-the-loop |

### 試験でとくに問われやすい比較・落とし穴

- **YAML の `mcp-servers` と JSON の `mcpServers`** のキー名の違い
- **`cancel-in-progress: true` と `queue: max`** は併用できない
- **CLI の対話的権限確認（`permissionRequest`）と、クラウド環境の非対話処理**の違い
- **Advisory〜Autonomous の4段階の自律レベル**と、それぞれに必要な統制のレベル
- **予防的・検出的・是正的**という3種のガードレールの分類
- 失敗の根本原因が「指示」「ツール」「環境」「ワークフロー」のどれに起因するかを見極める判断軸

### 学習の進め方（推奨）

1. **フェーズ1**: モジュール0・1・6（基礎概念と自律性・ガードレールの考え方）を押さえる
2. **フェーズ2**: モジュール2（ツール・MCP・環境、最重点ドメイン）を重点的に、可能であれば実際に `.agent.md` や `mcp.json` を書いて手を動かす
3. **フェーズ3**: モジュール3・4（メモリ・評価・マルチエージェント）
4. **フェーズ4**: 模擬試験で知識の抜けを確認し、ドメイン2・4・5を中心に復習する

---

## 参考リソース

- [GitHub Certified: Agentic AI Developer 認定ページ](https://learn.microsoft.com/credentials/certifications/agentic-ai-developer/)
- [Study guide for Exam GH-600](https://learn.microsoft.com/credentials/certifications/resources/study-guides/gh-600)
- [Developing in Agentic AI Systems Part 1 of 2](https://learn.microsoft.com/training/paths/gh-developing-agentic-systems-1)
- [Developing in Agentic AI Systems Part 2 of 2](https://learn.microsoft.com/training/paths/github-agentic-systems-part-two/github-agentic-systems-part-two)
- [Foundations of Agentic AI in GitHub（モジュール）](https://learn.microsoft.com/training/modules/foundations-agentic-ai/)
- [Designing Agent Architecture and SDLC Integration（モジュール）](https://learn.microsoft.com/training/modules/design-agent-architecture-integration/)
- [Tooling, MCP, and Agent Execution Environments（モジュール）](https://learn.microsoft.com/training/modules/agent-tooling-mcp-execution-environments/)
- [Memory, State, and Evaluation（モジュール）](https://learn.microsoft.com/training/modules/memory-state-evaluation/)
- [Multi-Agent Systems and Orchestration（モジュール）](https://learn.microsoft.com/training/modules/multi-agent-systems-orchestration/)
- [Governance, Guardrails, and Operations（モジュール）](https://learn.microsoft.com/training/modules/governance-guardrails-operations/)
- [Course GH-600T00-A: Developing in Agentic AI Systems](https://learn.microsoft.com/training/courses/gh-600t00)
- [Model Context Protocol 公式仕様](https://modelcontextprotocol.io/)
- [VS Code ドキュメント: Agents（実装レベルの一次情報。付録の対応表も参照）](https://code.visualstudio.com/docs/agents/overview)
- [VS Code ドキュメント: Agent Customization（instructions・custom agents・MCP・hooks）](https://code.visualstudio.com/docs/agent-customization/overview)
- [vscode-docs リポジトリ（ドキュメントのMarkdownソース）](https://github.com/microsoft/vscode-docs/tree/main/docs/agents)

> 本ドキュメントは、上記の公式情報および複数の非公式スタディガイド（GitHubコミュニティ有志によるまとめ）を参考に、英語の一次情報をベースとして日本語でまとめたものです。試験は現在ベータ版として提供されているため、実際の出題範囲・出題比率は正式版で変更される可能性があります。最新情報は必ず公式ページで確認してください。

---

## 付録: VS Code ドキュメントから深掘りする

Microsoft Learn のラーニングパスは各ドメインの**概念**を短くまとめたものであり、実際の設定ファイルの書式・コマンド・UI操作といった**実装レベルの詳細**は、GitHub Copilot が現在最も深く統合されている **VS Code の公式ドキュメント（code.visualstudio.com/docs/agents 以下）** に体系的にまとまっている。GH-600 の6ドメインは VS Code ドキュメントの「Agents」セクションの章立てとほぼ1対1で対応しているため、各モジュールの本文で言及した概念に迷ったら、以下の対応表からたどって一次情報を確認するとよい。

VS Code ドキュメントのトップ階層は次の6つ。すべて `https://code.visualstudio.com` 配下。

- `/docs/agents/` — Agents（概要・使い方）
- `/docs/agents/concepts/` — 概念（ハーネス、ツール、メモリ、信頼性 の設計思想）
- `/docs/agents/run/` — 実行時の使い方（承認、ツール、メモリ、サブエージェント）
- `/docs/agent-customization/` — カスタマイズ（instructions、custom agents、MCP、hooks）
- `/docs/agents/reference/` — リファレンス（設定・MCP構成・hooksスキーマ）
- `/docs/agents/guides/` / `/docs/agents/agent-troubleshooting/` — ガイド・トラブルシューティング

### ドメイン0（導入）・ドメイン1: アーキテクチャと SDLC

| ページ | 内容 | リンク |
|---|---|---|
| Overview | Agents 機能全体の入口 | [/docs/agents/overview](https://code.visualstudio.com/docs/agents/overview) |
| Agents Quickstart | 最初のエージェントセッションを実行する | [/docs/agents/quickstart](https://code.visualstudio.com/docs/agents/quickstart) |
| Agents Tutorial | チュートリアル形式での実践 | [/docs/agents/agents-tutorial](https://code.visualstudio.com/docs/agents/agents-tutorial) |
| Concepts: Agents | エージェントの基本概念（本ガイドの0-1に対応） | [/docs/agents/concepts/agents](https://code.visualstudio.com/docs/agents/concepts/agents) |
| Concepts: Agent Harnesses | 計画・実行の分離を担う「エージェントハーネス」の設計 | [/docs/agents/concepts/agent-harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses) |
| Concepts: Agent Host Architecture | エージェント実行基盤のアーキテクチャ | [/docs/agents/concepts/agent-host](https://code.visualstudio.com/docs/agents/concepts/agent-host) |
| Run: Choose an Agent Harness | ハーネスの選び方・権限分離の実践 | [/docs/agents/run/agent-harnesses](https://code.visualstudio.com/docs/agents/run/agent-harnesses) |
| Run: Plan Work | Plan フェーズと Todoリストによるタスク管理 | [/docs/agents/run/planning](https://code.visualstudio.com/docs/agents/run/planning) |
| Run: Automations | SDLC に組み込む定期実行・自動化タスク | [/docs/agents/run/automations](https://code.visualstudio.com/docs/agents/run/automations) |
| Run: Artifacts | セッション中に生成される成果物の扱い | [/docs/agents/run/artifacts](https://code.visualstudio.com/docs/agents/run/artifacts) |
| Best Practices | エージェント運用のベストプラクティス集 | [/docs/agents/best-practices](https://code.visualstudio.com/docs/agents/best-practices) |
| Guides: Configure AI for your project | プロジェクト指示・専門エージェントの設計ガイド | [/docs/agents/guides/customize-copilot-guide](https://code.visualstudio.com/docs/agents/guides/customize-copilot-guide) |

### ドメイン2: ツール使用と環境相互作用（最重点）

| ページ | 内容 | リンク |
|---|---|---|
| Concepts: Tools | 組み込み・MCP・拡張機能ツールの分類 | [/docs/agents/concepts/tools](https://code.visualstudio.com/docs/agents/concepts/tools) |
| Run: Use Tools | ツールの自動選択・承認・ターミナルコマンド実行 | [/docs/agents/run/tools](https://code.visualstudio.com/docs/agents/run/tools) |
| Customize: Instructions | `copilot-instructions.md` 等のカスタム指示 | [/docs/agent-customization/custom-instructions](https://code.visualstudio.com/docs/agent-customization/custom-instructions) |
| Customize: Custom Agents | `.agent.md` によるカスタムエージェント定義 | [/docs/agent-customization/custom-agents](https://code.visualstudio.com/docs/agent-customization/custom-agents) |
| Customize: MCP | MCP サーバーの追加・管理 | [/docs/agent-customization/mcp-servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers) |
| Reference: MCP Configuration | MCP設定ファイルの形式・コマンド・設定項目リファレンス | [/docs/agents/reference/mcp-configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) |
| Guides: MCP Dev Guide | MCPサーバーを自作する開発者向けガイド | [/docs/agents/guides/mcp-developer-guide](https://code.visualstudio.com/docs/agents/guides/mcp-developer-guide) |
| Customize: Agent Skills | 複数のエージェント間で使い回せる「Agent Skills」 | [/docs/agent-customization/agent-skills](https://code.visualstudio.com/docs/agent-customization/agent-skills) |
| Customize: Plugins | Agent Plugins 標準に基づく拡張 | [/docs/agent-customization/agent-plugins](https://code.visualstudio.com/docs/agent-customization/agent-plugins) |
| Customize: Prompt Files | 再利用可能なプロンプトファイル | [/docs/agent-customization/prompt-files](https://code.visualstudio.com/docs/agent-customization/prompt-files) |
| Tool Sets | プロンプト・カスタムエージェント用にツールをグループ化 | [/docs/agent-customization/tool-sets](https://code.visualstudio.com/docs/agent-customization/tool-sets) |
| Run: Remote Agent Sessions | SSH/Dev Tunnels 経由のリモート実行環境 | [/docs/agents/run/remote-agent-sessions](https://code.visualstudio.com/docs/agents/run/remote-agent-sessions) |
| Settings Reference | AI/エージェント関連の全設定項目 | [/docs/agents/reference/ai-settings](https://code.visualstudio.com/docs/agents/reference/ai-settings) |

### ドメイン3: メモリ、状態、実行の管理

| ページ | 内容 | リンク |
|---|---|---|
| Run: Memory | メモリツールによる文脈保持・学習 | [/docs/agents/run/memory](https://code.visualstudio.com/docs/agents/run/memory) |
| Concepts: Sessions & Handoff | セッションという作業単位と、エージェント間の引き継ぎ | [/docs/agents/concepts/sessions](https://code.visualstudio.com/docs/agents/concepts/sessions) |
| Concepts: Context | コンテキスト管理の全体像 | [/docs/agents/concepts/context](https://code.visualstudio.com/docs/agents/concepts/context) |
| Workspace Context | セマンティック検索・grep等によるコードベース理解 | [/docs/agents/reference/workspace-context](https://code.visualstudio.com/docs/agents/reference/workspace-context) |
| Manage Sessions | セッションの一覧・切り替え・管理 | [/docs/agents/run/sessions/manage-sessions](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions) |
| Session History | 過去セッションの履歴確認 | [/docs/agents/run/sessions/session-history](https://code.visualstudio.com/docs/agents/run/sessions/session-history) |
| Guides: Context Engineering | コンテキストエンジニアリングの実践フロー | [/docs/agents/guides/context-engineering-guide](https://code.visualstudio.com/docs/agents/guides/context-engineering-guide) |
| Guides: Optimize AI Credit Usage | モデル選択・ツール範囲によるコンテキスト最適化 | [/docs/agents/guides/optimize-usage](https://code.visualstudio.com/docs/agents/guides/optimize-usage) |

### ドメイン4: 評価、エラー分析、チューニング

| ページ | 内容 | リンク |
|---|---|---|
| OpenTelemetry Monitoring | OpenTelemetryによるエージェント利用状況の監視（評価シグナル収集） | [/docs/agents/guides/monitoring-agents](https://code.visualstudio.com/docs/agents/guides/monitoring-agents) |
| Guides: Get an Agent Back on Track | 誘導・チェックポイント復元によるセッション回復 | [/docs/agents/guides/get-agent-back-on-track](https://code.visualstudio.com/docs/agents/guides/get-agent-back-on-track) |
| Run: Review & Revert Changes | 差分・チェックポイント・Source Controlによる変更レビュー | [/docs/agents/run/review-code-edits](https://code.visualstudio.com/docs/agents/run/review-code-edits) |
| Guides: Test Code with AI | AIによるテスト追加・実行・カバレッジ確認 | [/docs/agents/guides/test-code-with-ai](https://code.visualstudio.com/docs/agents/guides/test-code-with-ai) |
| Guides: Test-Driven Development | TDDワークフローの構築 | [/docs/agents/guides/test-driven-development-guide](https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide) |
| Troubleshooting | ログ・診断ツールによるトラブルシューティング全般 | [/docs/agents/agent-troubleshooting/troubleshooting](https://code.visualstudio.com/docs/agents/agent-troubleshooting/troubleshooting) |
| Debug Chat Interactions | Agent Logs / Chat Debug view でのツール呼び出し検査 | [/docs/agents/agent-troubleshooting/chat-debug-view](https://code.visualstudio.com/docs/agents/agent-troubleshooting/chat-debug-view) |
| Diagnose Prompt Caching | プロンプトキャッシュのミス診断（コスト・レイテンシ最適化） | [/docs/agents/agent-troubleshooting/cache-explorer](https://code.visualstudio.com/docs/agents/agent-troubleshooting/cache-explorer) |
| FAQ | よくある質問 | [/docs/agents/agent-troubleshooting/faq](https://code.visualstudio.com/docs/agents/agent-troubleshooting/faq) |

### ドメイン5: マルチエージェント調整

| ページ | 内容 | リンク |
|---|---|---|
| Run: Subagents | コンテキストを分離したサブエージェントへのタスク委譲 | [/docs/agents/run/subagents](https://code.visualstudio.com/docs/agents/run/subagents) |
| Guides: Delegate Two Tasks Without Mixing Their Changes | 独立した2タスクを競合させずに委譲・統合する実践例 | [/docs/agents/guides/delegate-two-tasks](https://code.visualstudio.com/docs/agents/guides/delegate-two-tasks) |
| Run: Agents Window | 並列エージェントセッションの実行・レビュー・PR完了 | [/docs/agents/run/agents-window](https://code.visualstudio.com/docs/agents/run/agents-window) |
| Configure the Agents Window | Agents Window のプロバイダー・レイアウト設定 | [/docs/agents/run/agents-window-configuration](https://code.visualstudio.com/docs/agents/run/agents-window-configuration) |
| Run: Chat View | エージェント実行の基本ビュー | [/docs/agents/run/chat-view](https://code.visualstudio.com/docs/agents/run/chat-view) |

### ドメイン6: ガードレールと説明責任

| ページ | 内容 | リンク |
|---|---|---|
| Concepts: Trust & Safety | 承認・レビュー・サンドボックス化の設計思想 | [/docs/agents/concepts/trust-and-safety](https://code.visualstudio.com/docs/agents/concepts/trust-and-safety) |
| Run: Approvals & Permissions | 権限レベル・ツール承認・ターミナル自動承認・サンドボックス | [/docs/agents/run/approvals](https://code.visualstudio.com/docs/agents/run/approvals) |
| Run: AI Security | 承認とサンドボックス化による開発環境の保護 | [/docs/agents/run/security](https://code.visualstudio.com/docs/agents/run/security) |
| Customize: Hooks | ライフサイクルフックによる自動化・検証・ポリシー適用（Preview） | [/docs/agent-customization/hooks](https://code.visualstudio.com/docs/agent-customization/hooks) |
| Reference: Hooks Reference | `PreToolUse`/`PostToolUse`/`SessionStart`/`Stop` 等の入出力スキーマ全リファレンス | [/docs/agents/reference/hooks-reference](https://code.visualstudio.com/docs/agents/reference/hooks-reference) |

> **補足**: `PreToolUse` フックの出力 `hookSpecificOutput.permissionDecision` は `"allow"` / `"deny"` / `"ask"` の3値を取り、複数のフックが同じツール呼び出しに反応した場合は**最も厳格な判定が優先される**（`deny` > `ask` > `allow`）。また `continue: false` を返すとセッション全体を停止でき、これは単一ツール呼び出しのブロックより強い制御である。この優先順位のロジックは、ドメイン6の「ガードレール違反対応の決定」を具体的な実装として理解するのに役立つ一次情報である。

### 使い方の推奨

1. 本ガイド内の各モジュールを読み、概念（なぜ必要か・試験でどう問われるか）を理解する
2. 上記の対応表から、気になったキーワード（`hooks`、`mcp-servers`、`subagents` など）に対応する VS Code ドキュメントのページを開き、実際の設定ファイル例・UIコマンド名・スキーマを確認する
3. 各ページ末尾の "Related resources" / 関連リンクをさらにたどることで、ドキュメント間のつながり（例: Hooks → Custom Agents → Subagents → Security）を追い、知識のヌケモレを防ぐ

これにより、Microsoft Learn の概念的な説明と、VS Code ドキュメントの実装レベルの詳細を往復しながら学習を進められる。
