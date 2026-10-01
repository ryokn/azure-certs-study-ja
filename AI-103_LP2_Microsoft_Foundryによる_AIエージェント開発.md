# AI-103: Microsoft Foundry による AI エージェント開発（Develop AI agents on Azure）

> **対象資格**: Microsoft Certified: Azure AI Apps and Agents Developer Associate
> **対象試験**: AI-103: Developing AI Apps and Agents on Azure（2026/04/16 時点のスキル測定範囲）
> **レベル**: 中級
> **コース**: AI-103T00-A の学習パス 2 / 4（**AI-102 には存在しなかった AI-103 固有の中心領域**）
> **主な対応ドメイン**: 「生成 AI とエージェント型ソリューションの実装（30–35%）」「Azure AI ソリューションの計画と管理（25–30%）」
> **元ラーニングパス**: [Develop AI agents on Azure](https://learn.microsoft.com/en-us/training/paths/develop-ai-agents-azure/)（全 9 モジュール）

---

## ラーニングパスの概要

AI エージェントを「いつ・どう作るか」を、**Microsoft Foundry Agent Service** と **Microsoft Agent Framework** を使って学ぶパス。単一エージェントの構築（ポータル / VS Code）から、ツール拡張（カスタムツール・MCP）、知識接続（Foundry IQ）、Microsoft 365 への公開、ノーコードのワークフロー、コードでのマルチエージェントのオーケストレーション、リモートエージェント間通信（A2A）までを網羅する。試験配分で最も重い領域（生成 AI とエージェント型ソリューション）の「Build agents by using Foundry」に直結する。

### 前提条件
- Azure の基礎、生成 AI の基礎（「Get started with artificial intelligence」を推奨）
- LP1（生成 AI アプリ）の内容（Responses API、ツール呼び出し、RAG）の理解

---

## モジュール構成

| # | モジュール名 | 概要 | 主な出題領域 |
|---|---|---|---|
| 1 | Develop AI agents with Microsoft Foundry and Visual Studio Code | Agent Service の概念、ポータル / VS Code での構築、テスト、デプロイ、公開 | エージェント構築 |
| 2 | Integrate custom tools into your agent | カスタムツール（関数、Azure Functions、OpenAPI、Logic Apps） | ツール統合 |
| 3 | Integrate MCP Tools with Azure AI Agents | MCP による動的ツール検出 | ツール統合 |
| 4 | Build knowledge-enhanced AI agents with Foundry IQ | 共有知識基盤とエージェントの RAG | 知識統合 / 検索 |
| 5 | Integrate your agent with Microsoft 365 | Teams / M365 Copilot への公開、Work IQ | 公開・運用 |
| 6 | Build agent-driven workflows using Microsoft Foundry | ビジュアルなワークフロー、Power Fx、HITL | オーケストレーション |
| 7 | Develop an AI agent with Microsoft Agent Framework | コードによるエージェント開発 | エージェント構築 |
| 8 | Orchestrate a multi-agent solution using the Microsoft Agent Framework | 5 つのオーケストレーションパターン | マルチエージェント |
| 9 | Discover Azure AI Agents with A2A | リモートエージェントの発見・呼び出し | マルチエージェント |

---

## モジュール 1: Microsoft Foundry と VS Code による AI エージェント開発

### 学習目標
- AI エージェントの目的と能力を説明する
- Foundry Agent Service の主要機能を説明する
- VS Code の Foundry 拡張を設定する
- 複数の開発アプローチでエージェントを構築・構成する
- ツールで能力を拡張する / プレイグラウンドでテストする / デプロイして統合する

### 1-1. AI エージェントと Foundry Agent Service

**AI エージェント**は、生成 AI を使って、ユーザーやプログラムに代わってタスクを理解・実行するソフトウェアサービス。事前定義ルールに従う従来のアプリと異なり、**文脈を理解し、判断し、目標達成のために行動**する。

#### 主な用途
パーソナル生産性 / リサーチ / 営業 / カスタマーサービス / 開発者（GitHub Copilot など）

#### エージェント特有のセキュリティリスクと対策（試験で問われやすい）

| リスク | 概要 |
|---|---|
| データ漏えい・プライバシー露出 | 機密データへのアクセス権を持つため、意図せず公開しうる |
| **プロンプトインジェクション** | 悪意ある入力で意図された挙動を上書きする |
| 不正アクセス・権限昇格 | 弱い認証 / アクセス制御で想定外のシステムにアクセス |
| データポイズニング | 学習・文脈データの汚染でバイアス / 不正確 / 危険な判断 |
| サプライチェーン脆弱性 | 外部 API・プラグイン・モデルエンドポイントへの依存 |
| 自律動作への過度な依存 | 意図しない実行（誤送金など） |
| 監査・ログの不足 | 悪用の検出・追跡ができない |
| モデル反転・出力漏えい | 出力から学習データを推測される |

**対策（security by design）**: **RBAC と最小権限**、プロンプトのフィルタ / 検証層、機微な操作の **HITL（人の承認）によるゲート**、**包括的なログとトレーサビリティ**、サードパーティ依存の定期監査、データドリフト / ポイズニングの検出。

#### Foundry Agent Service の概要
**フルマネージド**で、コンピュートやストレージを管理せずにエージェントを構築・デプロイ・スケールできる。ポータルまたはアプリ（**50 行未満**のコード）から作成可能。

**エージェントの種類**

| 種類 | 内容 |
|---|---|
| **Declarative（宣言型）— Prompt-based agent** | モデル + 指示 + ツール + プロンプトで構成する単一エージェント。**最も一般的** |
| **Declarative — Workflow agent** | **YAML** で定義するマルチエージェントのオーケストレーション |
| **Hosted agent（ホスト型）** | **コードで作成してコンテナ化**し、Foundry がホスト。ロジックと実行を完全に制御できる |

**主な機能**
- **自動ツール呼び出し**: モデル実行・ツール起動・結果返却のライフサイクルをサービスが処理
- **安全に管理されるデータ**: 会話状態を **Responses API** 経由で管理
- 豊富な**ツールカタログ**（コード実行、ファイル検索、Web 検索、Azure / 外部 API 連携）
- モデル選択、**エンタープライズ級セキュリティ**（**キーレス認証**、組み込みのコンテンツセーフティフィルタ）
- **ストレージのカスタマイズ**（プラットフォーム管理 or 自前の Azure Blob）
- **オブザーバビリティとトレーシング**

### 1-2. 開発アプローチ

| 観点 | Foundry ポータル | Visual Studio Code（Foundry 拡張） |
|---|---|---|
| 向く場面 | **クイックプロトタイプ**、視覚的構成、**集中管理**、非技術者との協業、トークン使用量・レイテンシ・評価のダッシュボード | **開発者中心のワークフロー**、アプリコードと同じ環境、**Git によるバージョン管理**、YAML の直接編集、ローカル開発 |
| 構成 | フォームとドロップダウン | **Agent Designer**（ビジュアル）+ **YAML** + コード生成 |

**VS Code 拡張の 3 セクション**: **Resources**（デプロイ済みモデル、宣言型エージェント、ホスト型エージェント、接続、ベクトルストア）/ **Tools**（モデルカタログ、モデルプレイグラウンド、**エージェントプレイグラウンド（リモート / ローカル）**、**Local Visualizer**、ホスト型エージェントのデプロイ）/ Help and Feedback。

**共通の開発フロー**: ①プロジェクトに接続 → ②エージェント作成 → ③指示（instructions）の構成 → ④ツール追加 → ⑤プレイグラウンドでテスト → ⑥反復 → ⑦デプロイ → ⑧アプリへ統合

**必須リソース**: **Foundry プロジェクト** + **モデルデプロイ**（GPT-4.1 など）。
**任意**: **Azure AI Search**（Foundry IQ / ファイル検索の高度な検索）、**Azure Storage**、**Azure Key Vault**（シークレット）、**Azure Functions**（カスタムツール）。

### 1-3. ツールでエージェントを拡張する

エージェントは、ユーザー要求に応じてツールの要否を判断し、パラメータ付きで呼び出し、結果を取り込んで自然言語で応答する（呼び出しライフサイクルは自動）。

**ツールカタログの 3 区分**: **Configured**（すぐ使える組み込み）/ **Catalog**（レジストリから追加、MCP サーバーを含む）/ **Custom**（OpenAPI などの独自ツール）。ポータルでは **Build > Tools**。

| ツール | 内容 |
|---|---|
| **Code Interpreter** | サンドボックスで Python を実行。計算・データ分析・グラフ・ファイル処理 |
| **File Search** | **直接アップロードした文書**を**ベクトルストア**に索引化し RAG。PDF / docx / txt / md など |
| **Bing Web Search** | リアルタイムのインターネット情報。**自動で引用を生成** |
| **Azure AI Search** | **既存の検索インデックス**に接続。**File Search との違い**: File Search はエージェントへ直接アップロードした文書、Azure AI Search は企業規模の既存インデックス |
| **OpenAPI tools** | **OpenAPI 3.0** 仕様の外部 API に接続（パラメータマッピングと応答解析は Foundry が処理） |
| その他 | Browser Automation、Computer Use、Image Generation、SharePoint、Microsoft Fabric、Deep Research、**Agent-to-Agent**、Custom Code Interpreter |

#### YAML によるエージェント定義（例）
```yaml
version: 1.0.0
name: research-assistant
model:
  id: 'gpt-4o-deployment'
instructions: |
  データ分析は Code Interpreter、最新情報は Bing Search を使う。
tools:
  - type: code_interpreter
  - type: bing_grounding
    bing_grounding:
      connection_id: "your-connection-id"
  - type: file_search
    file_search:
      vector_store_ids:
        - "vectorstore-123"
```

#### MCP サーバーの種類（Foundry のツールカタログ）
- **Remote MCP servers**: 外部にホスト。**本番で最も一般的**
- **Local MCP servers**: ローカルで実行。**開発中のテスト向け**
- **Custom MCP servers**: 独自実装

**ベストプラクティス**: 組み込みツールから始める / 要件に合わせて必要なツールだけ追加（**ツールごとにレイテンシが増える**）/ 指示で「いつ使うか・**使わないか**」を明示 / ナレッジを最新に保つ / プレイグラウンドで呼び出しを検証。

### 1-4. テスト・デプロイ・公開（**デプロイ ≠ 公開**）

#### テスト戦略
Happy path / **エッジケース** / **境界（範囲外要求）** / **マルチターン** / **ツール呼び出し**の各テストを行い、結果を記録して回帰を検出。

#### デプロイ（Deploy）
- 構成を**プロジェクト内**に保存し、チームで試せる状態にする（ポータルの Save、VS Code の **Save to Foundry**。ホスト型は **Deploy to Microsoft Foundry**）
- スコープは**プロジェクト内**

#### 公開（Publish）— 試験の重要ポイント
**公開**は、エージェントをプロジェクトのワークスペースから**マネージドな Azure リソース「Agent Application」**に昇格させ、**外部から呼び出し可能な安定エンドポイント**を作る。

| 生成されるもの | 内容 |
|---|---|
| **Agent Application** | 専用の呼び出し URL、認証ポリシー、**Entra エージェント ID** を持つ Azure リソース |
| **Deployment** | アプリケーション内の特定バージョンの実行インスタンス（開始 / 停止のライフサイクル管理） |

- **エンドポイント形式**: `https://<foundry-resource>.services.ai.azure.com/api/projects/<project>/applications/<app>/protocols/openai/responses`（**Responses API プロトコル**）。**新バージョンを公開しても URL は不変**
- **更新**: **Publish Updates** を実行すると、**トラフィックの 100% が新バージョンへ**自動でルーティング
- **認証**: **Microsoft Entra ID**。呼び出し側は Agent Application に対する **Azure AI User** ロールが必要。**API キー認証は非対応**
- **重要**: 公開したエージェントには**プロジェクトの共有 ID とは別の専用 Entra ID** が付与され、**権限は自動で引き継がれない**。エージェントがアクセスするリソースに対して **RBAC ロールを再割り当て**しないと、開発中に動いたツール呼び出しが公開後に**認可エラー（403）**になる
- **ステートレス**: Agent Application エンドポイントは現在**ステートレスな Responses API のみ**対応。マルチターンは**クライアント側で会話履歴を保持**する

#### 統合パターン
Web アプリ / API 駆動のワークフロー（イベント・スケジュール）/ チャットボット（セッション ⇔ 会話）/ バックグラウンド自動化。VS Code の **View Code** で統合コードを生成可能。

#### 本番運用の考慮
**Application Insights** による監視（応答時間・ツール成功率・エラー・トークン）、マネージド ID と最小権限、コスト管理（トークン上限・レート制限）、**指数バックオフ付きリトライ**、入力検証。

---

## モジュール 2: エージェントにカスタムツールを統合する

### 学習目標
- カスタムツールの利点を説明する
- カスタムツールの選択肢を把握する
- Foundry Agent Service でカスタムツールを組み込んだエージェントを構築する

### 2-1. カスタムツールの選択肢

| 選択肢 | 概要 | 向く場面 |
|---|---|---|
| **Custom function（関数呼び出し）** | 関数の構造をエージェントに記述し、**呼び出すべき関数と引数を返す**。**コード内で処理** | カスタムロジック・ワークフローの統合 |
| **Azure Functions** | サーバーレス。**トリガーとバインディング**でイベント駆動。ストレージキュー経由で入出力 | イベント駆動アプリ、既存の Functions 資産 |
| **OpenAPI 仕様ツール** | **OpenAPI 3.0** で外部 API に接続。標準化された自動統合 | 公開 / 既存 API の活用 |
| **Azure Logic Apps** | **ローコード / ノーコード**でワークフロー化し、アプリ・データ・サービスを接続 | ノーコードの連携 |

### 2-2. 実装の要点

#### 関数ツール
```python
function_tool = FunctionTool(
    name="recent_snowfall",
    parameters={
        "type": "object",
        "properties": {"location": {"type": "string", "description": "The city name"}},
        "required": ["location"],
        "additionalProperties": False,
    },
    description="Get recent snowfall totals for a given location.",
    strict=True,
)
agent = project_client.agents.create_version(
    name="snowfall-agent",
    definition=PromptAgentDefinition(model="gpt-4.1", instructions="...", tools=[function_tool]),
)
```
- エージェントは `create_version` + **`PromptAgentDefinition`**（model / instructions / tools）で作成する

#### Azure Functions ツール
`AzureFunctionTool` に **入力バインディングと出力バインディング（`storage_queue`: キュー名とキューサービスのエンドポイント）**と関数定義を渡す。エージェントはキュー経由で関数にリクエストを送り、結果を処理する。

#### OpenAPI ツール
- 仕様 JSON を用意し `OpenApiTool`（`OpenApiFunctionDefinition`）で登録
- **サポートされる認証は 3 種類**: **anonymous / API key / managed identity**

> **宣言型の考え方**: カスタムツールを「明示的に呼ぶ」コードは不要。**意味のある関数名と十分に説明されたパラメータ**を与えれば、エージェント自身がいつ・どう呼ぶかを判断する。

---

## モジュール 3: MCP ツールを Azure AI エージェントに統合する

### 学習目標
- MCP サーバーとクライアントの、ツール検出・呼び出しにおける役割を説明する
- MCP ツールを**非同期関数としてラップ**し、エージェントに登録する
- 実行時に MCP ツールを動的に呼び出すエージェントを構築する

### 3-1. MCP と動的ツール検出

**Model Context Protocol (MCP)** は、エージェントがツールを**実行時に自動で発見・利用**するための標準プロトコル。

| 利点 | 内容 |
|---|---|
| **動的ツール検出** | サーバーからツール一覧と説明を自動取得。従来 API の手動統合・更新と違い**「一度統合すれば済む」** |
| **LLM 間の相互運用性** | コアモデルを切り替えても統合を作り直さずに済む |
| **標準化されたセキュリティ** | 一貫した認証方式で、API ごとに鍵 / 認証を管理せずに済む |

**動的検出の効果**: ツールの追加・更新・削除をサーバー側で集中して行え、**エージェントのコード変更や再デプロイが不要**。拡張性・モジュール性・保守性・柔軟性が向上。

### 3-2. サーバーとクライアントの構成

| コンポーネント | 役割 |
|---|---|
| **MCP サーバー** | ツールのレジストリ。**`FastMCP("server-name")`** で初期化し、Python の型ヒントと docstring からツール定義を自動生成。関数に **`@mcp.tool`** デコレータを付けて公開。HTTP で提供 |
| **MCP クライアント** | MCP サーバーと Azure AI Agent Service の**橋渡し** |

**クライアントの 3 つの仕事**
1. **`session.list_tools()`** で利用可能なツールを検出
2. ツールをラップする **Python の関数スタブ**を生成
3. その関数をエージェントに**登録**

**登録の流れ**
- クライアントが MCP クライアントセッションを初期化
- 各ツールを **`session.call_tool(tool_name, tool_args)`** を呼ぶ**非同期関数**でラップ
- 関数群を **`FunctionTool`** にまとめ、エージェントの **toolset** に登録

> **用語の整理**: モジュール 3 の方式は「MCP クライアントが検出 → 関数にラップ → `FunctionTool` として登録」。一方、モジュール 1 の**ツールカタログ経由の MCP サーバー（Remote / Local / Custom）**や、Foundry IQ の **`MCPTool`** はプラットフォームが MCP 接続を扱う方式。試験では、どちらの文脈か（自前でラップするか、Foundry に任せるか）を区別して読むこと。

---

## モジュール 4: Foundry IQ による知識強化エージェント

### 学習目標
- RAG が、リアルタイム情報への接続でどう「知識問題」を解決するか説明する
- **Foundry IQ** が**複数エージェントが共有する知識基盤**を提供する仕組みを説明する
- 知識ベースのデータソース（Azure AI Search / Blob Storage / SharePoint / OneLake）を構成する
- エージェントの指示で検索挙動と一貫した引用を制御する
- 本番で検索品質をテスト・監視する

### 4-1. Foundry IQ とは

**Azure AI Search 上に構築された、エージェント向けのマネージドな知識プラットフォーム**。RAG（ベクトル DB、埋め込みパイプライン、検索チューニング、インフラ保守）を**エージェントごとに作る必要をなくし**、**共有サービス**として複数エージェントから使えるようにする。

- **知識ベース（knowledge base）**は、**技術的な保存場所ではなく業務ドメイン**（例: 「製品ドキュメント」「HR ポリシー」）単位で情報を整理する。SharePoint・Blob・OneLake・既存インデックスを**1 つの知識源**としてまとめられる
- **データソース追加時の処理**: ①**Discovery**（文書の探索）→ ②**Processing**（チャンク化と埋め込み）→ ③**Indexing**（検索可能化）→ ④**Monitoring**（変更時に自動で再インデックス）
- **組み込みの検索インテリジェンス**: 質問を解析 → 検索戦略を選択（単純な事実はキーワード検索、複雑な質問は**セマンティック検索 + クエリ拡張**）→ 関連度でランク付け（トークン削減）→ **引用を提供**
- **MCP で接続**: エージェントは**知識ベースを MCP ツールとして利用**する

```python
knowledge_tool = MCPTool(
    server_label="product-docs",
    server_url=f"{search_endpoint}/knowledgebases/product-documentation/mcp",
)
agent = project_client.agents.create_version(
    agent_name="product-support-agent",
    definition=PromptAgentDefinition(
        model="gpt-4o-mini",
        instructions="製品の質問は知識ベースで回答し、必ず出典を示す。",
        tools=[knowledge_tool],
    ),
)
```

**共有の利点**: 「製品ドキュメント」知識ベースをサポートエージェントと開発者エージェントが共有し、「HR ポリシー」は従業員アシスタントだけが使う、というようにエージェントごとに必要な知識だけに接続できる。知識ベースの改善は**接続中の全エージェントに即座に反映**される。

### 4-2. データソースの種類と選び方

| データソース | アクセス種別 | 向く場面 |
|---|---|---|
| **Azure AI Search Index** | Indexed | 既にインデックスがあり、**セマンティックランキング・フィルタ・カスタムスコアリング**などを使いたい |
| **Azure Blob Storage** | Direct | Azure 上の文書ファイル（PDF / docx / txt / md / HTML）。**インデックスを自前で構築・保守しない**分、ファイルから知識ベースまで直接 |
| **Web** | Real-time | **Bing** による最新の公開情報。出典の制御が弱いため、正確性・検証が重要な用途には**インデックス済みの管理されたソース**を |
| **SharePoint (Remote)** | Real-time | 事前インデックスなしで**リアルタイムに検索**。**SharePoint の権限を自動で尊重**。最もシンプル |
| **SharePoint (Indexed)** | Indexed | **Azure AI Search にインデックス化**。高速、**カスタムアナライザー / エンリッチメントパイプライン / 他ソースとの統合**など高度な検索 |
| **OneLake** | Direct | **Microsoft Fabric のレイクハウス**内の非構造化データ |

#### SharePoint Remote と Indexed の比較（試験頻出）

| 項目 | Remote | Indexed |
|---|---|---|
| アクセス方法 | リアルタイムクエリ | 前処理済みインデックス |
| 応答時間 | SharePoint 依存 | **高速** |
| 保守 | インデックス不要 | インデックス更新が必要 |
| 高度な検索 | 限定的 | **Azure AI Search の全機能** |
| データの鮮度 | **常に最新** | インデックス更新スケジュール依存 |
| 権限の扱い | **SharePoint の権限を尊重** | インデックス作成時に構成 |

**選択ガイド**: SharePoint で簡単 + 常に最新 → Remote／SharePoint で高度な検索 → Indexed／Azure 上のファイル → Blob／Fabric → OneLake／既存インデックス → Azure AI Search Index／公開の最新情報 → Web。**複数ソースを 1 つの知識ベースに併用可能**（内部 SharePoint を主に、Web を補助など）。

### 4-3. 検索挙動の制御（instructions）

検索が不安定になる原因は、エージェントが**いつ・どう**知識ベースを使うか分かっていないこと。理想は「**検索し、引用し、知識ベースに基づいて回答する**」挙動。

| 挙動 | 評価 |
|---|---|
| 学習データから回答 | 一般論で、自社の実際のポリシーではない |
| 検索するが引用しない | 正しくても検証できない |
| **検索 + 引用 + グラウンディング** | **これが目標** |

**効果的な指示に含める 3 要素**
1. **いつ検索するか**（常に知識ベースを検索し、学習データに頼らない）
2. **どう引用するか**（出典表記の形式）
3. **わからないときの動作**（知識ベースに答えがない場合のフォールバック）

**テストの観点**: 単純な事実質問 / **複数文書の統合が必要な質問**（複数引用）/ **知識ベース範囲外**（適切なフォールバック）/ 曖昧な質問（確認質問）。応答は **Grounding / Citation / Relevance / Completeness** で評価する。

テストコードでは `openai_client.conversations.create()` で会話を作り、`responses.create(conversation=..., extra_body={"agent": {"name": agent.name, "type": "agent_reference"}})` でエージェントを参照して呼び出す。

**エージェント種別ごとの方針**: 顧客向け → 不確かなら推測せず専門担当へ誘導／社内リサーチ → 複数ソースを統合し確信度を示す／専門家 → 範囲を限定し、解釈・法的助言は担当部署へ。

**本番での監視**: 引用頻度、フォールバック頻度、質問タイプ、検索精度。

---

## モジュール 5: エージェントを Microsoft 365 と統合する

### 学習目標
- Foundry エージェントの M365 への公開オプションを説明する
- ポータルから **Teams** と **Microsoft 365 Copilot** に公開する
- **Work IQ** で M365 データにアクセスする
- 統合したエージェントをテスト・トラブルシュートする

### 5-1. 公開オプション

公開すると、エージェントは開発資産から、**専用エンドポイント・独立した ID・ガバナンス機能**を持つマネージド Azure リソース（**Agent Application**）になる。

- **専用の呼び出し URL**（バージョン更新後も不変）
- **エージェント ID**（開発プロジェクトとは別の Entra ID）
- **ユーザーデータの分離**（あるユーザーの入力・やり取りが他のユーザーに見えない）
- Agent Application は**ルーティング層**。新バージョン公開時にトラフィックが自動で新デプロイへ

#### Microsoft 365 への公開
| 項目 | 内容 |
|---|---|
| 作成されるもの | **Azure Bot Service** リソース（M365 ⇔ エージェントのメッセージ中継）、**Microsoft Entra ID アプリ登録**、M365 の**公開パッケージ** |
| 結果 | Teams の**エージェントストア**で見つけられるようになる |
| 直接公開（ポータル） | ウィザードで上記を作成。**迅速な展開 / ロジックを Foundry 内に保つ**場合に最適 |
| **Microsoft 365 Agents Toolkit** | **プロキシアプリ**を作成して Foundry エージェントに接続。**カスタム SSO、高度なミドルウェア、マルチ環境のデプロイパイプライン**が必要な複雑なシナリオ向け |

#### 公開スコープ（試験頻出）

| スコープ | 内容 | 向く場面 |
|---|---|---|
| **Shared** | **管理者承認なし**で即時利用可。Teams の **Your agents** に表示 | 個人テスト、小規模チームのパイロット |
| **Organization** | テナント全員が **Built by your org** から利用。**管理者の承認が必要** | 本番展開 |

#### その他の公開チャネル
**Web アプリのプレビュー**（デモ・関係者テスト）/ **安定した API エンドポイント**（REST）/ **Azure Bot Service チャネル**（Slack、Telegram、Twilio（SMS）、Facebook など）。

#### 公開の前提条件
- Foundry プロジェクトの **Azure AI Project Manager** ロール
- Agent Application スコープの **Azure AI User** ロール
- **Azure Bot Service** リソースを作成できるサブスクリプション
- **Entra ID でアプリを登録**する権限
- カスタムアプリとボットを許可する M365 テナント

> **再掲（重要）**: 公開後、エージェントは**自分専用の ID** で Azure リソースに認証する。Azure AI Search など**ツールが使うサービスには、公開後のエージェント ID に権限を付与し直す**必要がある。

### 5-2. Work IQ — M365 データへのアクセス

**Microsoft Work IQ** は、AI アシスタントを **Microsoft 365 Copilot のデータ**に接続する **CLI 兼 MCP サーバー**。メール、会議、ドキュメント（SharePoint / OneDrive）、Teams メッセージ、People の情報を自然言語で問い合わせられる。

| 項目 | 内容 |
|---|---|
| 動作モード | **CLI モード**（`workiq ask -q "..."`、スクリプトや簡易クエリ）/ **MCP サーバーモード**（GitHub Copilot 等の AI アシスタントから自動利用） |
| インストール | `npm install -g @microsoft/workiq`、`npx -y @microsoft/workiq mcp`、Copilot CLI のプラグイン。VS Code では MCP 構成に追加。初回は **EULA の承諾**（`workiq accept-eula`） |
| 前提 | Node.js（ローカル CLI）、**Copilot ライセンス付きの M365 サブスクリプション**、Entra テナントでの **Work IQ アプリの管理者同意** |
| セキュリティ | **M365 Copilot のセキュリティモデルを継承**。**ユーザーが閲覧権限を持つデータのみ**、**データを保存しない（オンデマンド取得）**、組織のセキュリティポリシー準拠、管理者が使用を監視・制御可能。Microsoft Graph を認証済みアイデンティティで利用 |
| 状態 | **プレビュー** |

> MCP の 3 つの能力: **Tools**（アクション）/ **Resources**（クエリ可能なデータ源）/ **Prompts**（定型テンプレート）。

---

## モジュール 6: Foundry によるエージェント駆動ワークフロー

### 学習目標
- **ノード・変数・エージェント出力**がワークフロー実行を制御する仕組みを説明する
- **構造化出力**と条件ロジックでリクエストをルーティングする
- **For-Each** ノードで複数入力をループする
- 低信頼度の項目に対する **HITL / エスカレーション**パターンを使う
- **Power Fx** でデータ操作と制御フローを行う

### 6-1. ワークフローとは

**ビジュアルな宣言型**で AI 駆動のアクションをオーケストレーションする機能。コードの代わりに、**接続されたノード**で「何が・いつ起こるか」を定義し、プラットフォームが実行と状態を管理する。AI 推論・ロジック・ユーザーとの対話を組み合わせる業務プロセス向け。**単一エージェントでは扱いにくい複雑・曖昧なタスク**を、分類・意思決定・解決など役割の異なるエージェントの組み合わせで処理できる。

### 6-2. ワークフローパターン

| パターン | 内容 | 向く場面 |
|---|---|---|
| **Sequential** | **固定の順序**でノードを実行し、出力を次へ渡す。予測可能 | パイプライン、多段階処理（検証 → エンリッチ → 応答）。学習の出発点 |
| **Human-in-the-loop** | **一時停止してユーザーの入力・承認を待ち**、その入力に基づき再開 | 承認、確認、不足文脈の補足 |
| **Group chat** | 固定経路ではなく、**文脈・ルール・中間結果で制御がエージェント間を移る** | 複数の専門エージェントが協調する複雑な要求（カスタマーサポート、複数領域の QA） |

### 6-3. ノードの種類

| ノード | 役割 |
|---|---|
| **Invoke（Invoke agent）** | プロジェクトのエージェントを呼ぶ／新規作成。出力は**自由テキスト**または**構造化出力（JSON）** |
| **Flow** | 実行経路の制御: **If/Else**（条件分岐）、**Go To**（別ノードへ移動）、**For Each**（リストを反復） |
| **Data transformation** | データ・変数の操作: **Set Variable / Reset Variable / Parse value** |
| **Basic chat** | ユーザーへのメッセージ送信 / 質問して入力を収集（変数と組み合わせ） |
| **End** | ワークフローの終了（最終結果 / ステータスを返せる） |

- ワークフローは**自動保存されない**ので、こまめに保存する
- ワークフローは**会話コンテキスト**内で実行され、チャットウィンドウで動作確認できる
- **変数**はノード間の**共有状態**

### 6-4. ワークフローへのエージェント追加
- **Invoke agent** ノードで、既存エージェントを参照するか新規作成。ツール・知識ベース・メモリ・**ガードレール**を構成可能
- エージェントは**複数のワークフローで再利用**可能（例: 1 つの分類エージェントを多数のフローで使い回す）
- **構造化出力（JSON スキーマ）**を、Invoke agent エディタの **Details** タブの parameters で定義。**応答がルーティングや変数代入を駆動する**場合に特に有効
- 出力は **Action settings** で変数に保存して以降のノードから参照

### 6-5. Power Fx
**Excel ライクなローコード言語**で、ワークフローの「接着剤」。データ操作・条件評価・制御フローをコードなしで記述する。

| 変数の種類 | 内容 |
|---|---|
| **System variables** | ワークフロー / 会話の文脈（現在のアクティビティ、最後のメッセージ、ユーザー情報） |
| **Local variables** | 実行中に取得・作成したデータ。以降のノードで使用（`Local.Input` など） |

| 目的 | 式の例 |
|---|---|
| 大文字化 | `Upper(Local.Input)` |
| 信頼度の判定（If/Else ノード向け） | `Local.Confidence > 0.8` |
| 分岐値 | `If(Local.Confidence > 0.8, "Proceed", "Escalate")` |
| 列の合計 | `Sum(Local.ItemList, Amount)` |
| 件数 / 空判定 | `Count(...)` / `IsBlank(...)` / `IsEmpty(...)` |
| 各要素に適用 | `ForAll(Local.ItemList, Upper(Name))` |

**典型例**: エージェントの**信頼度スコアがしきい値以上なら自動処理、未満なら人にエスカレーション**する If/Else。For-each + 変数 + 条件で、複数チケットの一括処理もノードの重複なく実現できる。

### 6-6. コードからワークフローを使う
- ポータルで作成すると**基盤の YAML 定義が生成**される。保存済みワークフローは**名前で呼び出せ**、YAML をダウンロードしてコードベースに含めることも可能
- **`AIProjectClient`** で接続し、**会話を作成**して、`responses.create(conversation=..., extra_body={"agent": {"name": workflow_name, "type": "agent_reference"}}, input=..., stream=True)` で実行
- ストリーミングのイベント: **`response.completed`**（最終応答）、**`response.output_item.done`**（個々の出力項目 / ワークフローアクション完了）
- **HITL を含む場合**は、アプリが一時停止を処理し、**会話に追加メッセージを送って再開**する
- 用途: Web アプリへの組み込み、API / マイクロサービス、バッチ処理、**CI/CD でのテスト自動化**、独自 UI

---

## モジュール 7: Microsoft Agent Framework による AI エージェント開発

### 学習目標
- Agent Framework で Foundry プロジェクトに接続する
- Agent Framework SDK で **Foundry Agent Service のエージェント**を作成する
- ツール（プラグイン関数）を統合する

### 7-1. Microsoft Agent Framework とは

**Semantic Kernel と AutoGen の次世代**フレームワーク（同じエンジニアリングチーム）。AutoGen の直感的なエージェント抽象と、Semantic Kernel のエンタープライズ機能（**セッションベースの状態管理、型安全性、実行フィルタ、テレメトリ**）を統合。**グラフベースのワークフロー**で、マルチエージェント実行経路を明示的に制御できる。すべてのエージェントは統一された **`Agent` 基底クラス**から派生。

| 構成要素 | 内容 |
|---|---|
| **Model clients** | 複数の AI プロバイダーへの統一インターフェース |
| **Agent session** | マルチターンでの会話コンテキストを保持する状態管理 |
| **Context providers** | 関連情報を動的に差し込むプラグ可能な**メモリ**コンポーネント |
| **Function tools** | カスタム関数を自動登録。**スキーマ生成はフレームワークが処理** |
| **MCP clients** | MCP を組み込みサポート（実行時の動的ツール検出） |
| **Middleware** | エージェント動作の前後を傍受・ログ・変更するフック |
| **Workflow orchestration** | sequential / concurrent / group chat / handoff のグラフベースワークフロー |

**全エージェント共通の機能**: **関数呼び出し**、**マルチターン会話**（履歴をローカル or サービス側で保持）、**構造化出力**（型安全・スキーマ検証）、**ストリーミング**、**サービス提供ツール**（コード実行・ファイル検索・Web 検索）。

#### プロバイダーとサービス側チャット履歴

| プロバイダー | サービス側チャット履歴 |
|---|---|
| **Foundry Agent Service** | **あり** |
| Azure OpenAI Responses | あり |
| OpenAI Responses | あり |
| Azure OpenAI Chat Completion | なし |
| OpenAI Chat Completion | なし |
| Anthropic Claude / Amazon Bedrock / GitHub Copilot / Ollama | なし |

> **Foundry が本番で推奨される理由**: **サービス側の会話履歴**により、セッションがターンをまたいで自動的に永続化され、アプリが状態を管理せずに済む。アプリが再起動・スケールアウトしても会話を継続できる。なお**プロバイダーを切り替えても、変わるのはクライアント構成だけでエージェントのロジックは書き換え不要**。

### 7-2. Foundry エージェントの作成手順
1. **Foundry プロジェクト**を用意（**プロジェクトエンドポイント**と**モデルのデプロイ名**）
2. **認証**: 多くの場合 **`DefaultAzureCredential`**（開発は Azure CLI、本番はマネージド ID）。キー / 接続文字列のハードコード不要
3. **Foundry チャットクライアント**を初期化（資格情報・エンドポイント・モデル名）
4. **エージェントを作成**（**instructions** と任意で **tools**）
5. **セッション**を開き、ユーザーメッセージを実行

**応答モード**: 非ストリーミング（完全な応答オブジェクト）/ ストリーミング（非同期で部分更新を受け取る。ユーザー向け UI に適する）。どちらも `text` プロパティで最終テキストを取得。

**履歴**: Foundry プロバイダーは**サービス側ストレージ**。サービス側履歴を持たないプロバイダーは、**セッションオブジェクトのメモリ内（ローカル）**で保持。ローカル履歴は短命 / ステートレス向けで、プロセス再起動をまたいで永続しない。

### 7-3. ツールの追加

**2 つのカテゴリ**
- **サービス提供ツール**（プロバイダーが実行）: **Code Interpreter / File Search / Web Search / Hosted MCP Tools / Azure AI Search / Foundry Toolboxes**（名前付き・バージョン管理された、ホスト型ツール構成のバンドル）
  - Azure AI Search、Bing Grounding、SharePoint などは**プレビュー / 実験的**で、他プロバイダーでは限定的
- **カスタム関数ツール**（自分で書いて登録）: 関数のシグネチャから**スキーマを自動生成**

**説明の付け方（2 通り）**
- **`Annotated` 型 + フィールドの説明**（関数の docstring がツールの説明になる）
- **`@tool` デコレータ**で名前と説明を明示（**Pydantic モデル**で厳密なスキーマも指定可）

**複数ツール**: 関数のリストを渡せば、モデルが会話に応じて自動で選ぶ（ルーティングコードは不要）。

**ツール承認（approval）**: ツールで承認モードを有効にすると、**エージェントが呼び出し前に一時停止して確認を求める**。**不可逆 / 高コスト / 機微データ**を扱う操作向け。`@tool` デコレータの **`approval_mode`** で**ツールごと**に設定。

**Agent as a tool**: 内側のエージェントを関数ツールに変換して外側のエージェントに渡し、タスクを委任する（専門エージェント + 調整役）。

**ベストプラクティス**: 説明を明確に / **全パラメータに注釈** / 意味のあるデータを返す / **ツールは単機能に** / **エラーは例外ではなく、モデルが理解できるエラーメッセージを返す**。

---

## モジュール 8: Microsoft Agent Framework によるマルチエージェントのオーケストレーション

### 学習目標
- Agent Framework SDK でエージェントを構築する
- 各オーケストレーションパターンをいつ・どう使うか理解する
- マルチエージェントソリューションを開発する

### 8-1. ワークフローの中核コンポーネント

| 要素 | 内容 |
|---|---|
| **Executors** | ワークフローの**主要な作業単位**。入力メッセージを受け、処理し、出力を生む。**AI エージェントまたはカスタムロジック**を表せる |
| **Edges** | executor 間のメッセージの流れとロジックを定義 |
| **Events** | オブザーバビリティとデバッグ用の組み込みイベント |
| **Checkpointing** | ワークフロー状態の保存と再開 |

**エッジの種類（試験頻出）**

| エッジ | 内容 | 例 |
|---|---|---|
| **Direct** | 1 つの executor から次へ直列に接続 | 入力収集 → 予約処理 |
| **Conditional** | 条件を満たすときだけ発火 | 空室なし → 代替日提案の executor |
| **Switch-Case** | 事前定義の条件で別々の executor へ振り分け | VIP は優良サービス、その他は標準 |
| **Fan-Out** | 1 つのメッセージを**複数の executor へ同時送信** | 航空券と宿泊を並行して確認 |
| **Fan-In** | 複数の executor のメッセージを**1 つに集約** | 旅程の要約 |

**組み込みイベント**: `WorkflowStartedEvent`、`WorkflowOutputEvent`、`WorkflowErrorEvent`、`ExecutorInvokeEvent`、`ExecutorCompleteEvent`、`RequestInfoEvent`（外部リクエスト発行時）。

### 8-2. 5 つのオーケストレーションパターン（最重要・比較表）

| パターン | 仕組み | 使う場面 | 避ける場面 | 主なクラス / 特徴 |
|---|---|---|---|---|
| **Concurrent（並行）** | **同じタスクを複数エージェントへ同時にブロードキャスト**し、結果を独立に収集。**エージェント同士は結果を共有しない** | ブレインストーミング、**アンサンブル推論**、**投票 / 合意（quorum）**、並列分析、速度重視 | エージェントが互いの成果に依存、厳密な順序・再現性、クォータ制約、共有データの競合、結果の統合が複雑 | **`ConcurrentBuilder`** + `participants()` + `build()`。`run` → `get_outputs()` |
| **Sequential（逐次）** | **パイプライン**。**固定順序**で、前のエージェントの出力が次の入力になる。**次に何をするかはエージェントが決めない** | 各段階が前段に依存、文書レビュー、データ変換、**段階的な改善（下書き → レビュー → 仕上げ）** | 段階が独立・並列化可、単一エージェントで足りる、早期の失敗を止める手段がない、動的ルーティングや反復が必要 | **`SequentialBuilder`**。`run_stream` → `WorkflowOutputEvent` |
| **Handoff（引き継ぎ）** | 文脈やユーザー要求に応じて、**エージェント間で制御を完全に移す**。**一度に動くのは 1 エージェント** | 最適なエージェントが事前に不明、専門性が処理中に判明、エスカレーション / フォールバック / エキスパートルーティング（カスタマーサポート） | エージェントと順序が固定、単純なルールベース、ルーティングの誤りがユーザー体験を損なう、**同時実行が必要**、無限ループの回避が難しい | 制御ワークフローで**分類結果による switch-case ルーティング**。`WorkflowBuilder`、**Default ケースを必ず用意** |
| **Group chat（グループチャット）** | **共有の会話**を複数エージェント（任意で人間）が行い、**チャットマネージャー**が次の発言者を選ぶ | ブレインストーミング、議論と合意形成、**maker-checker ループ**、リアルタイムの人の監督、**会話が単一スレッドに集約され透明・監査可能** | 単純な委任・直線的パイプライン、速度要件、決定論的な階層ワークフロー、**マネージャーが完了を判定できない**、エージェントが多すぎる（**3 つ以下を推奨**） | **`GroupChatBuilder`**、カスタム **`GroupChatManager`** |
| **Magentic** | **Magentic マネージャー**が、進捗に応じて**計画・委任・適応**する。**動的な task ledger**（目標・サブゴール・実行計画）を構築・更新 | 複雑でオープンエンド、解決経路が不明、**人がレビューできる計画書を生成**したい、エージェントが外部システムを操作するツールを持つ | 解決経路が固定・決定論的、計画書が不要、単純なタスク、**速度優先**（計画を重視するため）、停滞やループが頻発しうる | **`MagenticBuilder`**。標準マネージャーに **max round / stall / reset** の上限を設定。`run_stream` |

**共通の開発フロー（全パターン）**
1. エージェントを定義 → 2. パターンを選び、オーケストレーションを作成（必要ならマネージャーエージェントを追加）→ 3. 任意でコールバック / 変換を構成 → 4. ランタイムを開始 → 5. タスクを実行 → 6. **非同期・ノンブロッキング**で結果を取得

**グループチャットマネージャーの呼び出し順（毎ラウンド）**
1. **`should_request_user_input`**（人の入力が必要か）
2. **`should_terminate`**（終了すべきか。例: 最大ラウンド到達）
3. **`filter_results`**（終了時に最終会話を要約・加工）
4. **`select_next_agent`**（継続時に次の発言者を選択）

**Maker-checker ループ**: maker（提案）と checker（レビュー・批評）が交互に回り、満足できるまで反復。ターン制の順序をチャットマネージャーが管理する。

**パターン選択の早見表**

| 状況 | 推奨 |
|---|---|
| 同じ問題を多角的に・並列に解きたい | Concurrent |
| 決まった順序で段階的に磨きたい | Sequential |
| 誰が担当すべきか会話中に決まる（エスカレーション） | Handoff |
| 議論・レビューを往復して合意したい | Group chat |
| 解決経路が未知で、計画づくりから任せたい | Magentic |

---

## モジュール 9: A2A による Azure AI エージェントの発見

### 学習目標
- **A2A プロトコル**と、マルチエージェントのオーケストレーションにおける役割を理解する
- モジュール化・協調的な問題解決のための**発見可能なエージェント**を設計する
- リモートエージェントを発見・呼び出す A2A 戦略を実装する

### 9-1. A2A プロトコル

**Agent-to-Agent (A2A) プロトコル**は、AI エージェントが相互に通信・協働するための標準。**文脈の共有、互いの能力の呼び出し、安全な情報交換**を定義する。**ベンダーやプラットフォームが異なるエージェント同士**でも連携できる。

| 利点 | 内容 |
|---|---|
| **協働の強化** | 異なるベンダー / プラットフォームのエージェントが文脈を共有して連携 |
| **柔軟なモデル選択** | **各 A2A エージェントが独自に LLM を選べる**（最適化 / ファインチューニングしたモデルをエージェントごとに）。**単一の LLM 接続に依存することがある MCP のシナリオとの違い** |
| **統合された認証** | 認証がプロトコルに組み込まれている |

> **MCP と A2A の使い分け（概念整理）**: **MCP は「エージェントがツールやデータに接続する」ための標準**、**A2A は「エージェント同士が発見し通信する」ための標準**。

### 9-2. Agent Skill と Agent Card

#### Agent Skill（エージェントができること）
| 要素 | 内容 |
|---|---|
| **ID** | スキルの一意の識別子 |
| **Name** | 人が読める名前 |
| **Description** | 詳細な説明 |
| **Tags** | 分類・発見のためのキーワード |
| **Examples** | プロンプト例 / 使用例 |
| **Input/Output Modes** | 対応するデータ形式 / メディアタイプ（text、JSON など） |

#### Agent Card（エージェントの「デジタル名刺」）
ルーティングエージェントやクライアントが取得して、エージェントの能力と使い方を発見するための構造化ドキュメント。

| 要素 | 内容 |
|---|---|
| Identity | 名前・説明・バージョン |
| **Endpoint URL** | A2A サービスの場所 |
| **Capabilities** | ストリーミング、プッシュ通知など対応する A2A 機能 |
| Default Input/Output Modes | 主に扱うメディアタイプ |
| **Skills** | 他のエージェントが呼び出せるスキル一覧 |
| **Authentication Support** | 認証が必要か |

### 9-3. サーバーの 3 要素とホスティング

| コンポーネント | 役割 |
|---|---|
| **Agent Card** | 能力・スキル・入出力モードを記述。**標準のエンドポイント `/.well-known/agent-card.json`** で公開。複数バージョンや、認証済みユーザー向けの**拡張カード（extended card）**も可能 |
| **Request Handler** | 受信リクエストを **Agent Executor** の `execute` / `cancel` にルーティング。**Task Store** でタスク・ストリーミングデータ・再購読を管理。**単純なエージェントでも Task Store が必要** |
| **Server Application** | Web フレームワーク（Python では **Starlette**）+ ASGI サーバー（**Uvicorn**）で HTTP を待ち受け、Agent Card とリクエストハンドラのエンドポイントを公開 |

**Agent Executor（`AgentExecutor` インターフェース）**
- **A2A プロトコルとエージェント固有のビジネスロジックの橋渡し**
- **`execute`**: リクエストを処理し、結果を**イベントキュー**経由で返す（メッセージ、タスク更新、アーティファクト）
- **`cancel`**: 実行中タスクのキャンセル。単純なエージェントでは**非対応**でもよい
- 入力は **`RequestContext`**、出力は **`EventQueue`** を使う

**セットアップ手順**: ①スキルと Agent Card を定義 → ②**Agent Executor + Task Store** をリクエストハンドラに接続 → ③Agent Card とリクエストハンドラをサーバーアプリに渡す → ④Uvicorn で起動。

### 9-4. クライアントの接続

1. サーバーの**ベース URL**を知る
2. **well-known エンドポイントから Agent Card を取得**
3. Agent Card でクライアントを初期化して接続

| リクエスト種別 | 内容 |
|---|---|
| **非ストリーミング** | メッセージを送り、完全な応答を待つ。単純なやり取り向け |
| **ストリーミング** | 処理に応じて段階的に応答を受け取る。**長時間タスク / リアルタイム更新**向け |

- 各リクエストには `role`（user など）とメッセージ内容を含め、**一意な ID**（生成 ID）を付けることが多い
- **応答は 2 種類**: **直接メッセージ**（テキストや構造化コンテンツ）/ **タスクベースの応答**（進行中タスクのオブジェクト。状態確認・結果取得・キャンセルのための後続呼び出しが必要）

**典型例**: 技術記事の作成で、タイトル生成エージェントとアウトライン生成エージェントの Agent Card をルーティングエージェントが取得し、タイトル → アウトラインの流れをオーケストレーションする。

---

## まとめ: ラーニングパス全体の重要ポイント

### 設計領域と主要ソリューションの対応

| 設計領域 | 主要なソリューション |
|---|---|
| エージェント種別 | **Prompt-based**（最も一般的）/ **Workflow**（YAML）/ **Hosted**（コンテナ・コード） |
| 開発環境 | **Foundry ポータル**（プロトタイプ・集中管理）/ **VS Code 拡張**（Git・YAML・コードファースト） |
| 組み込みツール | Code Interpreter / File Search / Bing Web Search / Azure AI Search / OpenAPI |
| カスタムツール | 関数 / Azure Functions / OpenAPI 3.0 / Logic Apps |
| 動的ツール検出 | **MCP**（Remote / Local / Custom）、`FastMCP`、`@mcp.tool`、`session.list_tools()` |
| 知識の共有 | **Foundry IQ**（業務ドメイン単位の知識ベース、MCP 接続） |
| 公開 | **Agent Application**（安定 URL、専用 Entra ID、Azure AI User ロール） |
| M365 連携 | Azure Bot Service + Entra アプリ。**Shared**（承認不要）/ **Organization**（管理者承認） |
| ノーコード編成 | **Foundry ワークフロー**（Invoke / Flow / Data transformation / Basic chat / End、**Power Fx**） |
| コード編成 | **Agent Framework**（Concurrent / Sequential / Handoff / Group chat / Magentic） |
| エージェント間通信 | **A2A**（Agent Card、`/.well-known/agent-card.json`、Agent Executor、Task Store） |

### 試験での重要ポイント

1. **デプロイと公開は別**。デプロイ = プロジェクト内、**公開 = Agent Application（外部から呼べる安定エンドポイント）**。
2. **公開すると専用の Entra ID が付与され、権限は引き継がれない**。RBAC の再割り当てが必要（403 の典型原因）。
3. **Agent Application は Entra ID 認証のみ（API キー非対応）**、呼び出し側は **Azure AI User** ロール。エンドポイントは**ステートレス**で、履歴はクライアントが保持。
4. **M365 公開スコープ**: Shared（管理者承認なし、小規模パイロット）/ Organization（管理者承認、本番）。
5. **File Search と Azure AI Search の違い**: 直接アップロードした文書 / 既存の企業規模インデックス。
6. **SharePoint Remote は常に最新で権限を尊重、Indexed は高速で高度な検索**。
7. **MCP は「エージェント ⇔ ツール」、A2A は「エージェント ⇔ エージェント」**。A2A では各エージェントが独自の LLM を選べる。
8. **オーケストレーションの選択**: 並列 = Concurrent、固定順 = Sequential、動的な担当切替 = Handoff、議論・maker-checker = Group chat（エージェントは 3 つ以下）、経路不明 + 計画書 = Magentic。
9. **Handoff では Default ケースを必ず用意**（無限ループ・想定外入力の対策）。
10. **サービス側チャット履歴があるのは Foundry Agent Service と Responses 系**。Chat Completion 系や他社プロバイダーはローカル履歴。
11. **ツール承認（approval）で HITL を実現**。不可逆・高コスト・機微な操作に適用。
12. **エージェントのセキュリティは多層**: 最小権限、プロンプトフィルタ、HITL 承認、ログとトレース、依存の監査。

### 補足（本ドキュメントの根拠について）
各モジュールのトップページ（学習目標・ユニット構成）と、主要ユニットの英語原文から作成した。**取得していないユニット**（各モジュールの演習・ナレッジチェック、モジュール 1 の VS Code セットアップ / エージェント構成の手順ユニット、モジュール 5 のポータル公開手順・Agents Toolkit・テスト、モジュール 6 の保守ユニット、モジュール 7 の演習など）の詳細は含まれていない。ライセンスやプレビュー状態（Work IQ、Hosted agents など）は変わりやすいため、試験直前に公式ページで確認すること。

---

## 参考リソース

- [学習パス: Develop AI agents on Azure](https://learn.microsoft.com/en-us/training/paths/develop-ai-agents-azure/)
- [AI-103 試験スタディガイド](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103)
- 各モジュール:
  - [Develop AI agents with Microsoft Foundry and Visual Studio Code](https://learn.microsoft.com/en-us/training/modules/develop-ai-agents-azure-vs-code/)
  - [Integrate custom tools into your agent](https://learn.microsoft.com/en-us/training/modules/build-agent-with-custom-tools/)
  - [Integrate MCP Tools with Azure AI Agents](https://learn.microsoft.com/en-us/training/modules/connect-agent-to-mcp-tools/)
  - [Build knowledge-enhanced AI agents with Foundry IQ](https://learn.microsoft.com/en-us/training/modules/introduction-foundry-iq/)
  - [Integrate your agent with Microsoft 365](https://learn.microsoft.com/en-us/training/modules/integrate-foundry-agent-with-m365/)
  - [Build agent-driven workflows using Microsoft Foundry](https://learn.microsoft.com/en-us/training/modules/build-agent-workflows-microsoft-foundry/)
  - [Develop an AI agent with Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/develop-ai-agent-with-semantic-kernel/)
  - [Orchestrate a multi-agent solution using the Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/orchestrate-semantic-kernel-multi-agent-solution/)
  - [Discover Azure AI Agents with A2A](https://learn.microsoft.com/en-us/training/modules/discover-agents-with-a2a/)
