# AI-103: Microsoft Foundry による生成 AI アプリ開発（Develop generative AI apps in Azure）

> **対象資格**: Microsoft Certified: Azure AI Apps and Agents Developer Associate
> **対象試験**: AI-103: Developing AI Apps and Agents on Azure（2026/04/16 時点のスキル測定範囲）
> **レベル**: 中級
> **コース**: AI-103T00-A（4 日間）の学習パス 1 / 4
> **主な対応ドメイン**: 「Azure AI ソリューションの計画と管理（25–30%）」「生成 AI とエージェント型ソリューションの実装（30–35%）」
> **元ラーニングパス**: [Develop generative AI apps in Azure](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)（全 6 モジュール）

---

## ラーニングパスの概要

Microsoft Foundry を使って、言語モデルと対話する生成 AI アプリケーションを構築するための基礎パス。モデル選定 → デプロイ → 評価 → SDK / Responses API による実装 → ツール連携 → 最適化（プロンプト・RAG・ファインチューニング）→ 責任ある AI という、アプリ開発の一連の流れを扱う。AI-103 では AI-102 と異なり、**プラットフォームが Foundry 中心**に変わり、**Responses API** と**ツール呼び出し**が前提になっている点が重要。

### 前提条件
- Azure と AI の基本概念に関する知識
- Python などでのプログラミング経験（試験・ラボは Python が前提）

---

## モジュール構成

| # | モジュール名 | 概要 | 主な出題領域 |
|---|---|---|---|
| 1 | Plan and prepare to develop AI solutions on Azure | Foundry・Foundry Tools・SDK・責任ある AI の全体像 | 計画と管理 |
| 2 | Select, deploy, and evaluate Microsoft Foundry models | モデルカタログ、ベンチマーク、デプロイ種別、評価 | 計画と管理 / 生成 AI |
| 3 | Develop a generative AI chat app with Microsoft Foundry | プロジェクト、エンドポイント、Responses API | 生成 AI |
| 4 | Develop generative AI apps that use tools | code_interpreter / web_search / file_search / function | 生成 AI |
| 5 | Optimize generative AI model performance with Microsoft Foundry | プロンプトエンジニアリング・RAG・ファインチューニング | 生成 AI |
| 6 | Implement a responsible generative AI solution in Microsoft Foundry | 害の特定・測定・軽減・運用、ガードレール | 計画と管理 |

---

## モジュール 1: AI ソリューション開発の計画と準備

### 学習目標
- アプリに実装できる一般的な AI 機能を識別する
- Microsoft Foundry と Foundry Tools の特徴・考慮事項を説明する
- AI プロジェクトに適した開発ツールと SDK を選択する
- 責任ある AI の考慮事項を説明する

### 1-1. Microsoft Foundry の構造

Microsoft Foundry は Azure 上の AI 開発プラットフォーム。単純なものを除き、**Foundry 経由で構築することが推奨**されている。提供物は次の 2 つ。

- **Microsoft Foundry ポータル**: Web ベースの GUI
- **Microsoft Foundry SDK**: プログラムからの操作（スクリプトや CI/CD から利用）

#### リソースとプロジェクトの関係

```
Azure サブスクリプション
└─ Foundry リソース（コンピュート・ストレージ・AI ツール等を提供）
    ├─ プロジェクト A（既定プロジェクト）
    ├─ プロジェクト B
    └─ Foundry Tools（リソース側でホスト）
```

- 1 つの **Foundry リソース**が 1 つ以上の**子プロジェクト**を持ち、うち 1 つが**既定プロジェクト**になる
- 開発者は**プロジェクト**単位で成果物を管理する
- 旧来の **hub ベース（classic）プロジェクト**とは別アーキテクチャ。試験は新しい「Foundry リソース + プロジェクト」構成が前提

#### プロジェクトで管理する資産

| 資産 | 内容 |
|---|---|
| **Models** | Foundry Models カタログから作成した LLM のデプロイ。プロジェクトエンドポイント（Foundry 固有 API）と Azure OpenAI エンドポイント（OpenAI API）の両方で利用可能 |
| **Agents** | LLM + 指示 + ツールを束ねた名前付き構成。**Foundry Agent Service** をプロジェクトエンドポイント経由で利用 |
| **Tools** | 組み込み機能（Web 検索、コードインタプリタ）や **MCP 接続**によるカスタム / サードパーティツール |
| **Knowledge** | 知識ストアへの接続。複数ソースを **Foundry IQ** で単一の MCP ベース知識接続にまとめられる |

### 1-2. Foundry Tools（旧 Azure AI Services / Cognitive Services）

生成 AI だけに頼らず、**既製の API・モデル**を使うことで、よりコスト効率が高く予測可能なソリューションにできる。

| ツール | 用途 |
|---|---|
| **Azure Language** | エンティティ抽出、感情分析、要約、会話言語モデル、質問応答 |
| **Azure Speech** | 音声認識（STT）、音声合成（TTS）、リアルタイム音声（Voice Live） |
| **Azure Translator** | 多言語のテキスト翻訳 |
| **Azure Document Intelligence** | 請求書・領収書・フォームからのフィールド抽出（事前構築 / カスタムモデル） |
| **Azure Content Understanding** | ドキュメント・画像・動画・音声のマルチモーダル解析 |

- クライアントアプリは、Foundry リソース内の**ツール固有のエンドポイント**に接続し、**キー**または**トークンベース認証**を使う
- 名称の変遷（Cognitive Services → AI Services → Foundry Tools）は API / SDK 名に残っている。**新規プロジェクトでは Foundry リソース内のツールを使う**

### 1-3. 開発ツールと SDK

| 区分 | 内容 |
|---|---|
| IDE / エディタ | Visual Studio、VS Code。**Foundry Toolkit for VS Code** 拡張でリソース管理、モデルデプロイ、プレイグラウンド、宣言型 / ホスト型エージェントの設定（YAML）、連携コード生成が可能 |
| GitHub / Copilot | ソース管理と開発支援 |
| **Microsoft Foundry SDK** | プロジェクトへ接続し、エージェント・Foundry IQ 知識ストア等の Foundry 固有資産へアクセス |
| **OpenAI API / SDK** | Foundry モデルでの OpenAI 互換チャットアプリ |
| **Foundry Tools SDK / REST** | サービス別ライブラリ。REST API でも利用可 |

### 1-4. 責任ある AI（概観）
詳細はモジュール 6 を参照。計画段階から「害の特定 → 測定 → 軽減 → 運用」を組み込む。

---

## モジュール 2: Foundry モデルの選定・デプロイ・評価

### 学習目標
- モデルカタログの探索とフィルタ
- 品質・安全性・コスト・性能のベンチマークによるモデル比較
- エンドポイントへのデプロイとプレイグラウンドでのテスト
- 手動 / 自動での性能評価と、評価メトリクスの使い分け

### 2-1. ベンチマークによるモデル選定

ベンチマークはポータルの 2 か所で確認できる。

- **モデルカタログの Model leaderboard**: 全モデルを品質・安全性・推定コスト・スループットで順位付け
- **各モデルカードの Benchmarks タブ**: 個別モデルの詳細と類似モデルとの比較

#### 品質（Quality）
- **Quality index**: 推論・知識・QA・数学・コーディング等の複数データセットの正確度を平均した指標（0〜1、高いほど良い）
- 使用データセット例: Arena-Hard、BIG-Bench Hard、GPQA、HumanEval+ / MBPP+（コード生成）、MATH、MMLU-Pro、IFEval（指示追従）

#### 安全性（Safety）
| 観点 | ベンチマーク | 読み方 |
|---|---|---|
| 有害行動の検出 | **HarmBench** | **Attack Success Rate (ASR)** が**低いほど安全** |
| 有害コンテンツ検出 | **ToxiGen** | **F1 が高いほど**暗黙的ヘイトの検出に優れる |
| 機微領域の知識 | **WMDP** | スコアが高いほど危険な能力に関する知識が多い |

#### コスト（Cost）
- 入力 / 出力それぞれ **100 万トークンあたり**の価格
- **Estimated cost**: 入力:出力 = **3:1** の想定比率で合算した単一指標（低いほど安価）

#### 性能（Performance）
| 区分 | 指標 |
|---|---|
| レイテンシ | mean、P50、P90、P95、P99、**TTFT（最初のトークンまでの時間）** |
| スループット | **GTPS**（生成トークン/秒）、**TTPS**（入出力合計トークン/秒）、トークン間隔 |

- リーダーボードの要約は **TTFT 平均（低いほど良い）** と **GTPS 平均（高いほど良い）**
- リアルタイム対話は低レイテンシ / 高スループット重視。バッチ処理ならコスト重視でよい

#### 比較機能
- **シナリオ別リーダーボード**（推論・コーディング・数学・QA・groundedness）: 用途が決まっているなら総合 Quality index より優先
- **トレードオフチャート**: 品質 vs コスト / スループット / 安全性。右上ほど両立
- **サイドバイサイド比較**: 2〜3 モデルを並べ、性能・モデル詳細（コンテキストウィンドウ等）・対応エンドポイント・機能（関数呼び出し、構造化出力、ビジョン）を比較

### 2-2. モデルのデプロイ

#### デプロイ種別（試験頻出）

| 種別 | 特徴 | 向く場面 |
|---|---|---|
| **Global Standard** | 任意リージョン、従量課金、**最大クォータ** | 一般的なワークロード。**可能な限りこれを使う**のが推奨 |
| **Global Provisioned** | 任意リージョン、**PTU（プロビジョニングスループットユニット）** 予約 | 予測可能な高スループット |
| **Global Batch** | 任意リージョン、**50% 割引**、24 時間以内の非同期 | 大規模な非同期ジョブ |
| **Data Zone Standard** | データを特定ゾーン（EU / US）内に保持、従量課金 | データゾーン準拠が必要 |
| **Data Zone Provisioned / Batch** | データゾーン内での PTU / バッチ | 同上 + 予測性能 / バッチ |
| **Standard**（リージョナル） | 単一リージョン、従量課金 | リージョン内データレジデンシー、低ボリューム |
| **Regional Provisioned** | 単一リージョンでの PTU 予約 | リージョン固定 + 予測性能 |
| **Developer** | 任意リージョン、従量課金、**ファインチューニング済みモデルの評価専用** | FT モデルの評価 |

**設計判断のポイント**
- データの所在要件 → Data Zone / Regional
- 安定した高スループット → Provisioned（PTU）
- 即時応答不要の大量処理 → Batch（50% 割引）
- 特に制約がなければ → Global Standard

#### デプロイ手順と設定
1. モデルカタログでモデルカードを確認（対応デプロイ種別を確認）
2. **Deploy** → 既定設定 or カスタム設定
3. パートナー / コミュニティのモデルは **Azure Marketplace サブスクリプション**の規約同意が必要。Azure が直接販売するモデル（Azure OpenAI の GPT-4o-mini 等）は不要
4. **デプロイ名**: 推論時に `model` パラメータへ指定するルーティング名。同一モデルの複数デプロイを区別できる
5. **マネージドコンピュート**型では VM SKU（Azure Machine Learning のコンピュートクォータが必要）とインスタンス数も指定

#### プログラムからの利用に必要な 3 点
| 項目 | 内容 |
|---|---|
| **エンドポイント URL** | プロジェクトエンドポイント（Foundry 固有）/ OpenAI v1 エンドポイント（互換性重視） |
| **認証** | キー、または **Microsoft Entra ID**（**本番環境で推奨**） |
| **デプロイ名** | `model` パラメータで指定 |

### 2-3. モデルの評価

#### 手動評価
| 方法 | 内容 |
|---|---|
| インタラクティブテスト | プレイグラウンドで質的に確認。**モデルのサイドバイサイド比較**も可能（システム指示・プロンプトを同期） |
| 構造化レビュー | テストケース群を人が 1〜5 点等で評価（関連性・情報量・エンゲージメント・正確性・安全性） |
| ユーザー調査 | 実ユーザーのフィードバック |

#### 自動評価メトリクス

**生成品質（AI 支援、評価用 GPT モデルを指定）**
| メトリクス | 見るもの |
|---|---|
| **Groundedness** | 回答が与えられたコンテキストに基づくか（**Groundedness Pro** は grounded / not grounded の二値） |
| **Relevance** | 質問に適切に答えているか |
| **Coherence** | 論理的な流れ・一貫性 |
| **Fluency** | 言語的な正しさ・自然さ |

**リスクと安全性**
- 自傷、ヘイト / 不公平、暴力、性的コンテンツ、**Protected material**（著作権等）、**Indirect attack（ジェイルブレイク）**
- 有害コンテンツ系は**欠陥率（defect rate）**＝重大度しきい値（通常 Medium）を超えた応答の割合で集計
- Protected material / Indirect attack の欠陥率は `（該当件数 / 総件数）× 100`

**NLP メトリクス（評価モデル不要、正解データが必要）**
| メトリクス | 特徴 | 向く用途 |
|---|---|---|
| **F1-score** | 生成と正解の共有単語の比率（適合率と再現率のバランス） | 分類・情報検索 |
| **BLEU** | n-gram の一致 | 機械翻訳 |
| **METEOR** | BLEU を拡張（同義語・語幹・言い換えを考慮） | 翻訳（柔軟な比較） |
| **ROUGE** | **再現率重視** | 要約 |
| **GLEU** | BLEU の文レベル版 | 文単位の評価 |

> NLP メトリクスは「明確な正解がある」タスク向き。自由度の高い生成には不向き。

#### 評価ジョブの作成
- **評価対象**: Model（デプロイ済みモデル）/ Agent / Dataset（事前生成済み出力）
- **データセット**: CSV / JSONL のアップロード、既存データセット、**合成データセット生成**
- 手順: メトリクス選択 → フィールドマッピング → システムプロンプト → 非同期ジョブ実行 → 結果確認
- **Evaluator library**: Microsoft 提供の評価器の閲覧、カスタム評価器の管理、バージョン管理

#### 結果に応じた改善
| 状況 | 打ち手 |
|---|---|
| 品質が低い | プロンプト改善 → モデル変更 → RAG → ファインチューニング（複雑さ / コストは増える） |
| 安全性に懸念 | コンテンツフィルタ（Azure AI Content Safety）、プロンプト強化、出力検証 |

評価ベンチマークは**開発の早い段階で確立**し、変更のたびに再実行して回帰を防ぐ。

---

## モジュール 3: Foundry で生成 AI チャットアプリを開発する

### 学習目標
- チャットアプリ開発プロセスを説明する
- モデルプレイグラウンドでモデルを試しコードサンプルを生成する
- エンドポイント・認証方式・クライアント SDK を選択する
- **Responses API** と **ChatCompletions API** で応答を生成する

### 3-1. エンドポイント・SDK・認証の選択

#### 2 つのエンドポイント
| エンドポイント | 形式 | 主な用途 |
|---|---|---|
| **プロジェクトエンドポイント** | `https://{resource-name}.services.ai.azure.com/api/projects/<project-name>` | Foundry SDK（`AIProjectClient`）。Foundry 固有機能 |
| **Azure OpenAI エンドポイント** | `https://{resource-name}.openai.azure.com/openai/v1` | OpenAI SDK。モデル推論 |

#### Foundry SDK を使う場合
```bash
pip install azure-ai-projects azure-identity openai
```
```python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

project_client = AIProjectClient(
    credential=DefaultAzureCredential(),
    endpoint=project_endpoint,
)
openai_client = project_client.get_openai_client()   # OpenAI 互換クライアント
```
- `AIProjectClient` は **OpenAI に対応物がない Foundry 固有操作**用: 接続の取得、プロジェクト設定、**トレーシングの有効化**、データセット / インデックス管理
- チャット機能自体は OpenAI SDK 由来のため、`openai` パッケージも必要

#### OpenAI SDK を使う場合
```python
from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://ai.azure.com/.default"
)
openai_client = OpenAI(
    base_url="https://{resource-name}.openai.azure.com/openai/v1/",
    api_key=token_provider,
)
```
- 通常は **`OpenAI` クライアント**（v1 エンドポイント）。特定バージョンの Azure OpenAI API が必要なときだけ **`AzureOpenAI`**（`api_version` 指定）

#### 認証方式
| 方式 | 位置づけ |
|---|---|
| **Microsoft Entra ID**（トークン） | **本番で推奨**。アプリが特定の ID（マネージド ID 等）で動作 |
| APIキー | 慎重に使う。**Azure Key Vault** に保管し、コードに直書きしない |
| 環境変数 | `OPENAI_BASE_URL` / `OPENAI_API_KEY` を設定すれば `OpenAI()` が自動利用 |

#### Foundry SDK と OpenAI SDK の使い分け（試験で問われやすい）
| 観点 | Foundry SDK | OpenAI SDK |
|---|---|---|
| 向く用途 | エージェント、ツール呼び出しと承認、**クラウド評価**、**トレーシング / オブザーバビリティ**、Foundry direct モデル、プロジェクトのメタデータ / 接続 / ガバナンス | OpenAI API との**最大互換性**、OpenAI ⇔ Azure OpenAI の移植性、Chat Completions / Responses / Images、Foundry 依存の最小化 |
| 制約 | — | エージェントや評価など Foundry 固有機能は使えない |

両者は**同一アプリ内で併用可能**（プロジェクト機能は Foundry SDK、推論は OpenAI SDK）。

### 3-2. Responses API（新規開発で推奨）

**Responses API** は、従来別々だった **ChatCompletions と Assistants の機能を統合**した、**ステートフル**なマルチターン応答生成 API。Foundry アプリでの応答生成では**推奨**で、多くのシナリオで ChatCompletions を置き換える。**Foundry direct モデル**（Phi、DeepSeek など Azure OpenAI 以外）でも動作する。

```python
response = openai_client.responses.create(
    model="gpt-4.1",                      # デプロイ名
    instructions="あなたは簡潔に答えるアシスタントです。",   # システムプロンプト相当
    input="Microsoft Foundry とは?",
    temperature=0.8,
    max_output_tokens=200,
)
print(response.output_text)
```

#### レスポンスオブジェクトの主なプロパティ
| プロパティ | 内容 |
|---|---|
| `output_text` | 生成テキスト |
| `id` | 応答の一意 ID |
| `status` | `completed` など |
| `usage` | 入力 / 出力 / 合計トークン数 |
| `model` | 使用モデル |

#### 生成制御パラメータ
- `temperature`（0.0〜2.0）: 高いほど創造的・多様
- `max_output_tokens`: 最大出力トークン数
- `top_p`: temperature の代替のランダム性制御（**両方を同時に調整しない**のが一般的な推奨）

#### 会話状態の管理（2 方式）

**① `previous_response_id` による連鎖（サーバー側で履歴を保持）**
```python
last_id = None
while True:
    response = openai_client.responses.create(
        model=model_name,
        instructions="...",
        input=user_text,
        previous_response_id=last_id,
    )
    last_id = response.id
```

**② 手動での会話履歴管理**
```python
history = [{"type": "message", "role": "user", "content": "機械学習とは?"}]
r1 = openai_client.responses.create(model="gpt-4.1", input=history)
history += r1.output                                   # アシスタント出力を追加
history.append({"type": "message", "role": "user", "content": "例を教えて"})
r2 = openai_client.responses.create(model="gpt-4.1", input=history)
```
手動管理が向くのは、**含めるメッセージを制御したい / 履歴の刈り込みでトークン上限を管理したい / DB に履歴を保存・復元したい**場合。

過去の応答は `openai_client.responses.retrieve(response_id)` で取得できる。

#### コンテキストウィンドウと コスト
1 回の実行で送られるのは次の**すべて**が連結・トークン化されたもの。
- システム指示、現在のプロンプト、会話履歴、**ツールスキーマ**（関数 / OpenAPI / MCP）、**ツール出力**、取得した記憶 / ドキュメント（RAG・file_search）

> SDK が状態管理を助けても、**トークン使用量は自動では安くならない**。

#### 応答性の確保
- **ストリーミング**: `stream=True`。イベント `response.output_text.delta`（差分）と `response.completed`（完了、ここで `response.id` を取得）
- **非同期**: `AsyncOpenAI` + `await`。長時間リクエストや並行処理向け

### 3-3. ChatCompletions API
- 定評があり、**多くのモデル / プラットフォームと互換**。既存コードの互換性が重要なときに選ぶ
- 新規開発では Responses API が推奨

---

## モジュール 4: ツールを使う生成 AI アプリ

### 学習目標
- 生成 AI ツールの能力を説明する
- `code_interpreter`、`web_search`、`file_search`、`function` ツールを使う

### 4-1. ツールの基本
- ツール呼び出しに対応したモデルをデプロイし、**Responses API** の `tools` 配列でモデルが使えるツールを指定する
- **既定ではモデルが（いつ・どのツールを）使うか判断**する。ツール選択ルールや `instructions` で誘導できる

```python
response = client.responses.create(
    model=model_deployment,
    instructions="You are a helpful AI assistant.",
    input="ヴィンテージコンピュータについて調べて",
    tools=[{"type": "web_search"}, {"type": "function", "name": "...", ...}],
)
```

### 4-2. 4 つのツール比較

| ツール | 役割 | 実行場所 | 主な用途 | 主な制約 |
|---|---|---|---|---|
| **code_interpreter** | モデルが Python コードを生成・実行 | サンドボックス（pandas / numpy / matplotlib 等） | データ分析、計算、ファイル変換、プロトタイピング | **外部ネットワーク不可**、タイムアウト、メモリ制約 |
| **web_search** | Web から最新情報を取得 | プラットフォーム側 | 時事、価格、ポリシー変更、事実確認 | 情報源の品質のばらつき、実行ごとに結果が変わる、地域 / ポリシー制限 |
| **file_search** | アップロード文書を**ベクトルストア**から意味検索 | プラットフォーム側 | 社内文書 Q&A、契約条項検索 | 文書品質依存、更新時は再インデックス |
| **function** | 開発者定義の関数を呼ぶ | **自分のアプリ** | 社内 API・DB・ワークフロー連携 | モデルは実行しない |

#### code_interpreter
```python
tools=[{"type": "code_interpreter", "container": {"type": "auto"}}]
```
- 流れ: リクエスト → モデルがコード生成 → サンドボックス実行 → 結果をモデルへ返却 → 応答
- 多くのモデルは内部的に **「python tool」** と呼ぶため、指示にもその語を使うと効果的
- エラーが出ればモデルが自動修正を試みる。生成コードは本番利用前に検証する

#### web_search
```python
tools=[{"type": "web_search"}]
```
- 時間依存の質問には「最新」「現在」や期間を明示する。重要な事実は独立検証する

#### file_search
```python
vector_store = client.vector_stores.create(name="policy-docs")
client.vector_stores.files.upload_and_poll(
    vector_store_id=vector_store.id,
    file=open("expenses_policy.pdf", "rb"),
)
response = client.responses.create(
    model=model_deployment,
    input="タクシー代の上限は?",
    tools=[{"type": "file_search", "vector_store_ids": [vector_store.id]}],
    include=["file_search_call.results"],     # 検索結果を含めてデバッグ・追跡
)
```
- 流れ: ファイルをベクトルストアへ → `tools` に `file_search` と `vector_store_ids` → モデルが検索 → 該当箇所を注入 → 応答
- ドメイン（HR / 法務 / 財務）ごとにベクトルストアを分けると精度が上がる
- **エンタープライズ規模で複数データストアにまたがる場合は Foundry IQ（エージェント向け）を検討**

#### function（関数呼び出し）— 最重要
> **重要な試験ポイント: モデルは関数を「実行」しない。呼び出しを要求するだけで、実行するのはアプリ。**

**フロー**
1. `tools` に関数定義を渡す
2. モデルがプロンプトを評価し、関数呼び出しが必要か判断
3. モデルが **`function_call` アイテム**（関数名と `call_id` 等）を出力
4. **アプリが該当関数を実行**
5. 結果を **`function_call_output`**（`call_id` と `output`）として入力に追加して再リクエスト
6. モデルが結果を取り込んで最終回答を生成

```python
function_tools = [{"type": "function", "name": "get_time", "description": "Get the current time"}]

response = client.responses.create(model=model_deployment, input=messages, tools=function_tools)
messages += response.output
for item in response.output:
    if item.type == "function_call" and item.name == "get_time":
        messages.append({
            "type": "function_call_output",
            "call_id": item.call_id,
            "output": get_time(),
        })
        response = client.responses.create(model=model_deployment, input=messages, tools=function_tools)
print(response.output_text)
```

**ベストプラクティス**: 単機能で小さく / 入力を検証（引数を信用しない）/ エラーはモデルが理解できる形で返す / 呼び出しをログ / **高影響な操作には明示的な認可**を要求

**制限**: 実行責任はアプリ側、予期しない引数が来うる、ツールのレイテンシが全体に加算される、重要判断には人のレビューが必要

---

## モジュール 5: 生成 AI モデルの性能最適化

### 学習目標
- システムメッセージ・few-shot・パラメータでプロンプトを最適化する
- **RAG** によるグラウンディングの適用場面と方法を理解する
- ファインチューニングで挙動の一貫性が上がる場面を識別する
- 3 戦略を比較し、組み合わせ方を判断する

### 5-1. 最適化の全体像

```
        コンテキストの最適化（モデルが知らない）→ RAG
プロンプトエンジニアリング（土台）
        モデルの最適化（挙動が安定しない）→ ファインチューニング
```
- **Optimize for context**: ドメイン知識が足りない → **RAG**
- **Optimize the model**: 形式・文体・トーンの一貫性が足りない → **ファインチューニング**
- プロンプトエンジニアリングは両方向の土台。**不足したら RAG / FT を重ねる**

### 5-2. プロンプトエンジニアリング

#### プロンプトの構成要素
システムメッセージ / ユーザーメッセージ / アシスタントメッセージ（過去の応答）/ 例（入出力ペア）

#### システムメッセージ設計チェックリスト
1. **役割**と期待される成果を示す
2. **境界**（避けるトピック・動作）を定義
3. **出力形式**を明示し一貫させる
4. **「不明なとき」の方針**（曖昧・範囲外・情報不足時にどうするか）

> システムメッセージは**挙動に影響するが遵守を保証しない**。コンテンツフィルタや評価と重ねて使う。

#### プロンプトパターン
| パターン | 内容 |
|---|---|
| **ペルソナ** | 特定の役割・視点で応答させる |
| **フォーマットテンプレート** | 出力構造（ホテル名・場所・星・価格帯など）を指定 |
| **Chain-of-thought** | 段階的に推論させる。**非推論モデル向け**（o シリーズ等の推論モデルは内部で処理） |
| **タスク分解** | 先に事実抽出 → 次に回答、のように分割 |
| **Few-shot / one-shot / zero-shot** | 例の数が複数 / 1 つ / なし |
| **明確な構文と区切り** | `---`、Markdown 見出し、XML タグで指示・本文・例を分離 |

**Recency bias（直近バイアス）**: プロンプト末尾の文章の影響が大きい。指示が守られないときは**重要指示を末尾で繰り返す**

#### モデルパラメータ
| パラメータ | 内容 | 目安 |
|---|---|---|
| **temperature** | ランダム性。高いほど創造的 | 事実系は低め（例 0.2）、創作は高め（例 0.7） |
| **top_p** | 確率上位の語彙に限定（0.9 なら上位 90%） | **temperature と top_p はどちらか一方だけ**調整 |

### 5-3. RAG（Retrieval Augmented Generation）

**グラウンディング**: 信頼できるデータを質問とともに与え、それに基づいて回答させる。未グラウンドのモデルは学習データのみに依存し、**もっともらしい誤り（捏造）**を出しうる。

#### RAG の 3 ステップ
1. **Retrieve（取得）**: データソースから関連情報を検索
2. **Augment（拡張）**: 取得結果をプロンプトにコンテキストとして追加
3. **Generate（生成）**: 拡張したプロンプトでモデルが回答

#### 埋め込み（Embedding）とベクトル検索
- **埋め込み**: テキストの意味を表す浮動小数点のベクトル。埋め込みモデル（Azure OpenAI の embedding モデル等）で生成
- 意味が近い文は、単語が違ってもベクトルが近くなる
- **コサイン類似度**: ベクトル間の角度で近さを測る（1 に近いほど類似）

#### Azure AI Search による検索
1. データを Foundry に追加（**Blob Storage / ADLS Gen2 / OneLake**、直接アップロード）
2. 埋め込みモデルで**インデックス**を作成（Azure AI Search に保存）
3. 質問を埋め込みに変換して類似コンテンツを検索

| 検索方式 | 内容 |
|---|---|
| **キーワード検索** | クエリ語とインデックス内テキストの完全一致 |
| **セマンティック検索** | 意味モデルでクエリの意味に一致 |
| **ベクトル検索** | 埋め込みによる意味的類似 |
| **ハイブリッド検索** | キーワード + セマンティック + ベクトルを組み合わせ。**生成 AI アプリで推奨** |

```python
client = project.get_openai_client()
response = client.responses.create(
    model="gpt-4o",
    input=[
        {"role": "system", "content": "旅行アドバイザーです。次のホテル情報で回答: " + retrieved_context},
        {"role": "user", "content": "パリのホテルは?"},
    ],
)
```

#### RAG が有効な場面
- **ドメイン固有 / 非公開知識**が必要
- **情報が頻繁に変わる**（再学習なしで最新を取得）
- **事実の正確性**が重要
- モデルの**学習データのカットオフ**以降の情報が必要

> 検索基盤を自前で管理せずエージェントに知識を渡したい場合は、マネージドな知識ストア **Foundry IQ** を検討する（LP2 で扱う）。

### 5-4. ファインチューニング

**ファインチューニング**: 事前学習済みモデルを、小さなタスク固有データセットでさらに学習し、内部の重みを調整して**挙動の一貫性**を高める。**LoRA（Low-Rank Adaptation）** を使い、全パラメータではなく一部のみ更新することで高速・低コストにする。

#### ファインチューニングが適する場面
- **一貫したスタイル / トーン**（ブランドボイス）
- **特定の出力形式**（スキーマ準拠の JSON など。few-shot では不十分なとき）
- **プロンプトの短縮**（長いシステムメッセージ・例を重みに埋め込み、トークンとレイテンシを削減）
- **蒸留（Distillation）**: 大型モデルの出力で小型モデルを学習し、低コスト・低レイテンシで同等品質を狙う
- **ツール利用の精度向上**（ツール選択・パラメータ生成）

> まず**標準モデルのベースライン性能を評価**する。ベースラインがなければ FT による改善 / 悪化を判断できない。

#### ファインチューニングの種類
| 手法 | 内容 | 向く場面 |
|---|---|---|
| **SFT（教師ありファインチューニング）** | プロンプトと応答のペア（ラベル付き）で学習 | タスクの進め方が明確 |
| **RFT（強化ファインチューニング）** | **グレーダー**が良い応答に報酬を与える反復フィードバック | 複雑・動的で解が多数ある、推論品質を上げたい |
| **DPO（Direct Preference Optimization）** | 好ましい / 好ましくない応答のペアで人間の好みに整合 | 従来の強化学習より軽量で同等に有効 |

SFT → DPO のように**組み合わせ**も可能。

#### 学習データの準備（JSONL）
```json
{"messages": [{"role": "system", "content": "あなたは旅行アドバイザーです。"}, {"role": "user", "content": "ヨーロッパのおすすめビーチは?"}, {"role": "assistant", "content": "ポルトガルのアルガルヴェがおすすめです。..."}]}
```
- 例ごとに**一貫したシステムメッセージ**を含める（空にすると精度が下がる）。**推論時も同じシステムメッセージを使う**
- 高品質で代表的な例を、**少なくとも数百件**
- アシスタント応答は、望むスタイル・形式・トーンそのものにする

#### 課題
学習コストと**モデルホスティングの時間課金**、データ品質（過学習 / 過少学習 / バイアス）、**ベースモデル更新時の再学習**、ハイパーパラメータ（**エポック数・バッチサイズ・学習率**）の試行錯誤、狭く特化しすぎると汎用タスクが劣化する **モデルドリフト**。

### 5-5. 戦略の比較と組み合わせ

| 戦略 | 実装時間 | 複雑さ | コスト | 向く用途 |
|---|---|---|---|---|
| **プロンプトエンジニアリング** | 短い | 低 | 低（トークン課金のみ） | トーン・形式・挙動の誘導、素早い反復 |
| **RAG** | 中 | 中 | 中（検索基盤 + ストレージ + トークン） | 事実の正確性、ドメイン知識、頻繁に変わるデータ |
| **ファインチューニング** | 長い | 高 | 高（学習 + ホスティング + トークン） | 挙動の一貫性、スタイル強制、プロンプト短縮、蒸留 |

**各戦略の限界**
- プロンプト: 長いプロンプトはトークンを消費し、複雑な指示は一貫して守られないことがある。**未学習の情報は与えられない**
- RAG: 検索サービス・インデックス・埋め込み処理が必要。**品質はインデックスの質とチャンク分割に依存**
- FT: 事前投資が最大。更新・要件変更で再学習が必要

**組み合わせ**
| 組み合わせ | 役割分担 |
|---|---|
| プロンプト + RAG（**最も一般的**） | 振る舞い（how）はシステムメッセージ、必要な事実（what）は RAG |
| プロンプト + FT | 基本のスタイルは FT、会話固有の文脈はシステムメッセージ |
| RAG + FT | スタイルは FT で安定、最新の事実は RAG |
| 3 つすべて | FT = 一貫した形式、RAG = 正確な知識、プロンプト = 会話固有の指示とガードレール |

#### 判断フレームワーク（段階的に追加）
1. **まずプロンプトエンジニアリング**（システムメッセージ・few-shot・パラメータ）
2. **正確性が重要なら RAG**（Azure AI Search）
3. **一貫性が重要なら FT**（詳細なプロンプトでも安定しない場合）
4. **必要に応じて組み合わせ**（全部が必須ではない）

---

## モジュール 6: Foundry での責任ある生成 AI の実装

### 学習目標
- 責任ある生成 AI 開発の全体プロセスを説明する
- 害を**特定・優先順位付け**する
- 害の存在を**測定**する
- 害を**軽減**する
- 責任ある展開・運用に備える

### 6-1. 全体プロセス: Map → Measure → Mitigate → Manage

| 段階 | 内容 |
|---|---|
| **Plan / Map（特定）** | 自ソリューションに関連する潜在的な害を洗い出し、優先順位付け |
| **Measure（測定）** | ベースラインを確立し、害の発生を測定（手動 + 自動評価） |
| **Mitigate（軽減）** | 多層で緩和策を適用し、再テストしてベースラインと比較 |
| **Manage（運用）** | 展開・運用の準備と継続的な管理 |

### 6-2. 軽減の 4 層（試験頻出）

| 層 | 内容 | 具体策 |
|---|---|---|
| **1. モデル層** | ソリューションの中核のモデル | 用途に**適切なモデルを選ぶ**（小さな分類タスクなら単純なモデルのほうが有害生成リスクが低い）、自データでの**ファインチューニング** |
| **2. 安全システム層** | プラットフォームレベルの設定 | Foundry の**ガードレール**: **コンテンツフィルタ**（重大度 safe / low / medium / high × カテゴリ: hate and fairness / sexual / violence / self-harm / task-adherence）、**プロンプトシールド**（システムプロンプトの回避など体系的な悪用の検出） |
| **3. システムメッセージとグラウンディング層** | モデルへ渡すプロンプトの構築 | システムメッセージによる挙動定義、グラウンディングデータの追加、**RAG** による信頼できるソースからの文脈取得 |
| **4. ユーザーエクスペリエンス層** | アプリの UI とドキュメント | 入力を特定の主題 / 種類に制約、**入出力の検証**、能力と限界・残存リスクについての**透明な説明** |

> 「コンテンツフィルタは安全システム層」「RAG はシステムメッセージとグラウンディング層」と**層と手段の対応**を覚えておくと選択問題で有利。

### 6-3. 本パスと試験ドメインの対応（責任ある AI）
試験の「責任ある AI の実装」では、ガードレール / コンテンツモデレーション / リスク検出、評価器・安全性評価、**トレースログによる監査**、承認ワークフロー、**エージェントの動作を監督モード・制約・ツールアクセス制御で統制**する、までが範囲。本パスは前半（ガードレール・評価）が中心で、エージェント統制は LP2 で補強される。

---

## まとめ: ラーニングパス全体の重要ポイント

### 設計領域と主要ソリューションの対応

| 設計領域 | 主要なソリューション |
|---|---|
| 構造 | **Foundry リソース → プロジェクト**（Models / Agents / Tools / Knowledge） |
| モデル選定 | **リーダーボード / ベンチマーク**（Quality index、ASR、Estimated cost、TTFT、GTPS） |
| デプロイ | **Global Standard**（既定）/ Provisioned（PTU）/ Batch（50% 割引）/ Data Zone（データ所在） |
| 認証 | **Entra ID（本番推奨）**、キーは Key Vault |
| 応答生成 | **Responses API**（推奨）、ChatCompletions（互換性） |
| プロジェクト機能 | **Foundry SDK**（エージェント・評価・トレーシング）、推論は OpenAI SDK でも可 |
| 外部連携 | `code_interpreter` / `web_search` / `file_search` / **`function`**（アプリが実行） |
| 知識の付与 | **RAG（ハイブリッド検索）**、Foundry IQ |
| 挙動の安定 | プロンプト → **ファインチューニング（SFT / RFT / DPO）** |
| 評価 | 手動 + AI 支援（Groundedness 等）+ NLP（F1 / BLEU / ROUGE） |
| 責任ある AI | **4 層の軽減**（モデル / 安全システム / システムメッセージ+グラウンディング / UX） |

### 試験での重要ポイント

1. **関数呼び出しは「モデルが要求し、アプリが実行」**。`function_call` → 実行 → `function_call_output`（`call_id`）の流れを説明できること。
2. **Responses API が新規開発の推奨**。`previous_response_id` による連鎖と、手動履歴管理の使い分け（刈り込み・DB 保存）を押さえる。
3. **Foundry SDK か OpenAI SDK か**: エージェント・評価・トレーシングが要るなら Foundry SDK、互換性・移植性重視なら OpenAI SDK。併用も可。
4. **デプロイ種別の選択**: データ所在 → Data Zone / Regional、予測可能な高スループット → Provisioned、大量非同期 → Batch。
5. **最適化の順序は「プロンプト → RAG → ファインチューニング」**。RAG は「知識」、FT は「振る舞い」の問題を解く。
6. **ハイブリッド検索が生成 AI で推奨**。キーワード + セマンティック + ベクトル。
7. **temperature と top_p はどちらか一方だけ調整**。
8. **ROUGE は要約（再現率）、BLEU / METEOR は翻訳、F1 は分類**。
9. **有害コンテンツ系の欠陥率はしきい値（通常 Medium）超過の割合**。
10. **本番の認証は Entra ID**。キーを使う場合は Key Vault。

### 補足（本ドキュメントの根拠について）
各モジュールのうち、ラーニング目標と構成は全モジュールのトップページから、技術的な詳細は主要ユニット（Responses API、エンドポイントと SDK、function / file_search / code_interpreter / web_search、ベンチマーク、デプロイ、評価、プロンプト、RAG、ファインチューニング、戦略比較、害の軽減、Foundry / Foundry Tools / 開発ツール）の英語版から作成した。**モジュール 6 の「害のマッピング / 測定 / 運用」の各ユニット詳細は本文を取得していない**ため、6-1 の各段階の説明は概要レベルに留めている。

---

## 参考リソース

- [学習パス: Develop generative AI apps in Azure](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)
- [AI-103 試験スタディガイド](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103)
- [コース AI-103T00-A](https://learn.microsoft.com/en-us/training/courses/ai-103t00)
- 各モジュール:
  - [Plan and prepare to develop AI solutions on Azure](https://learn.microsoft.com/en-us/training/modules/prepare-azure-ai-development/)
  - [Select, deploy, and evaluate Microsoft Foundry models](https://learn.microsoft.com/en-us/training/modules/model-catalog-evaluate/)
  - [Develop a generative AI chat app with Microsoft Foundry](https://learn.microsoft.com/en-us/training/modules/foundry-sdk/)
  - [Develop generative AI apps that use tools](https://learn.microsoft.com/en-us/training/modules/use-generative-ai-tools/)
  - [Optimize generative AI model performance with Microsoft Foundry](https://learn.microsoft.com/en-us/training/modules/optimize-generative-ai-model-performance/)
  - [Implement a responsible generative AI solution in Microsoft Foundry](https://learn.microsoft.com/en-us/training/modules/responsible-ai-studio/)
