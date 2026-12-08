---
title: GH-300（GitHub Copilot）直前対策ガイド
subtitle: Copilot を日常的に使っている開発者向け・公式 Study Guide（2026年8月7日版）準拠
source: Microsoft Learn「Study guide for Exam GH-300: GitHub Copilot」Skills measured as of August 7, 2026（ページ更新 2026-12-01 JST 確認）
checked: 2026-12-03
---

# GH-300（GitHub Copilot）直前対策ガイド

このガイドは **Markdown が正本** です。閲覧用 HTML（`gh-300-study-guide.html`）は `scripts/build_html.py` でこのファイルから生成します。HTML を直接編集しないでください。

- 想定読者: GitHub Copilot を日常的に使っており、**直前の短時間で合格ラインに届かせたい** 開発者
- 方針: 日常操作の説明は最小限。**公式仕様・ひっかけ・プラン差・データ保持/学習利用・コンテンツ除外・組織ポリシー/監査ログ・著作権補償・責任ある AI・プロンプト設計・テスト/セキュリティ** に絞る
- 表記: [NEW] は 2026 年に仕様が変わった項目（試験問題が旧仕様のまま出る可能性があるため、新旧両方を押さえる）。「要確認」は一次情報で確定できなかった項目
- 模擬試験の問題・解答はこのガイドには含めません（模擬試験は別の HTML で提供する方針）

## 第0章 試験概要と直前の進め方
<!-- badge: 概要 | 最初に読む -->

### 0.1 試験の基本情報

| 項目 | 内容 | 出典・備考 |
|---|---|---|
| 試験コード / 名称 | GH-300: GitHub Copilot | Microsoft Learn 認定ページ |
| レベル | Intermediate（中級） | 同上 |
| 試験時間 | 100 分（監督付き、インタラクティブ問題あり） | 同上 |
| 合格点 | 700 点以上（1,000 点満点のスケールスコア） | Study Guide |
| 問題数 | **非公開（要確認）**。受験者報告では 48〜65 問程度 | コミュニティ報告のため参考値 |
| 出題形式 | 単一選択・**複数選択（受験者報告では約 1/3）**・ドラッグ&ドロップ等 | 参考値 |
| 言語 | 英語・スペイン語・ポルトガル語（ブラジル）・韓国語・**日本語** | 認定ページ |
| ローカライズ版の更新 | 英語版更新の **約 8 週間後**。遅れる場合あり | Study Guide |
| 有効期間 | GitHub 認定は 2 年（Microsoft の更新プロセスへ移行中） | 認定ページ |
| 再受験 | 初回不合格から 24 時間後に再受験可（以降は間隔が変動） | 認定ページ |
| 受験料 | 国・地域により異なる（**要確認**: 申込画面で確認） | 認定ページ |
| 試験中の Microsoft Learn 参照 | GitHub 試験では不可（受験者報告） | 参考値 |
| 出題対象 | 主に GA 機能。広く使われていればプレビュー機能も出題され得る | Study Guide |

> [!NOTE] 採用した一次情報の版
> Microsoft Learn の GH-300 Study Guide「**Skills measured as of August 7, 2026**」を採用（ページの updated_at は 2026-11-30 22:40 UTC ＝ 2026-12-01 07:40 JST、参照日 2026-12-02）。変更ログでは 8/7 版で「IDE で Copilot を使用する」「Copilot の機能を使用する」「セーフガードの適用とトラブルシューティング」が **Minor（軽微）** 変更。

### 0.2 出題ドメインと配点（本ガイドの章順）

<!-- fig:domains -->
図解の要点: 配点の大きい順に章を並べています。25〜30% の「機能の使用」だけで全体の約 3 割。残り 5 ドメインはほぼ均等なので、**ひっかけの密度が高い順**（プライバシー → データ → プロンプト → 生産性）に並べています。

| 章 | 公式ドメイン（英語） | 日本語 | 配点 | 換算（50〜65 問想定） | 重要度 |
|---|---|---|---|---|---|
| 1 | Use GitHub Copilot features | Copilot の機能を使用する | 25–30% | 約 13〜20 問 | ★★★ 最重要 |
| 2 | Use GitHub Copilot responsibly | Copilot を責任を持って使用する | 15–20% | 約 8〜13 問 | ★★★ |
| 3 | Configure privacy, content exclusions, and safeguards | プライバシー・コンテンツ除外・セーフガードを構成する | 10–15% | 約 5〜10 問 | ★★★（ひっかけ最多） |
| 4 | Understand GitHub Copilot data and architecture | Copilot のデータとアーキテクチャを理解する | 10–15% | 約 5〜10 問 | ★★ |
| 5 | Apply prompt engineering and context crafting | プロンプトエンジニアリングとコンテキスト作成を適用する | 10–15% | 約 5〜10 問 | ★★ |
| 6 | Improve developer productivity with GitHub Copilot | Copilot で開発者の生産性を向上させる | 10–15% | 約 5〜10 問 | ★★ |

> [!WARN] 公式ページの「GitHub Copilot features (25–30%)」重複について（要確認）
> Skills at a glance と認定ページの評価項目一覧には「Use GitHub Copilot features (25–30%)」とは別に「**GitHub Copilot features (25–30%)**」が並んでいますが、本文に対応する小項目はありません。7 ドメインとすると最小配点の合計が 105% となり 100% を超えるため、**掲載上の重複と判断し 6 ドメインとして扱います**。

### 0.3 日常ユーザーが落としやすいポイント（最重要 12）

日常使いで身につくのは「操作」です。試験が問うのは「**誰が・どのプランで・どこまで・何が保存されるか**」です。

| # | 落とし穴 | 正しい理解（試験向け） | 章 |
|---|---|---|---|
| 1 | コンテンツ除外は個人でも設定できる | **Business / Enterprise のみ**。設定できるのはリポジトリ管理者・Org オーナー・Enterprise オーナー | 3 |
| 2 | コンテンツ除外はセキュリティ境界 | **境界ではない**。IDE が渡す型情報などの間接利用・シンボリックリンク・リモート FS・サードパーティ MCP は対象外になり得る | 3 |
| 3 | 除外設定は即時反映 | IDE では **最大 30 分**。待てない場合は手動リロード | 3 |
| 4 | IDE のチャット内容は 28 日保存 | Business/Enterprise の既定では **IDE のチャットと補完は保持しない**。GitHub.com・Mobile などその他は **28 日** | 4 |
| 5 | 個人プランのデータは学習に使われない | [NEW] 2026-04-24 以降、Free/Pro/Pro+/Max は **オプトアウトしない限り学習に使われ得る**。Business/Enterprise は **使われない** | 4 |
| 6 | 著作権補償は全プラン | **Business / Enterprise のみ**、対象は **未改変の出力**。[NEW] 2026-04-03 以降、重複検出フィルターの有効化は補償の必須条件ではない | 3 |
| 7 | 公開コード一致フィルターは全文一致を見る | 提案と周辺約 **150 文字（平均 65 lexemes）** を公開コードと照合。一致は提案の **1% 未満** | 3 |
| 8 | 複数 Org のポリシーは常に厳しい方 | 多くの機能は **最も緩い（least restrictive）**。公開コード一致・メトリクス API など機微なものだけ **最も厳しい** | 1 |
| 9 | 監査ログでプロンプトが見られる | 監査ログは **設定・ライセンス変更とエージェント活動**。ローカルのプロンプトは **含まれない**。保持 **180 日** | 1 |
| 10 | Copilot のレビュー承認で必須承認を満たせる | 既定では **必須承認にカウントされない**（設定で有効化した場合のみ可） | 1 |
| 11 | プロンプトは長いほどよい | 4S: **Single / Specific / Short / Surround** | 5 |
| 12 | `gh copilot suggest` は廃止済みだから出ない | 拡張は **2025-10-25 に廃止**され、現行は単体の **`copilot`**。ただし試験では旧拡張（`suggest` / `explain` / `--target` / `ghcs`）が今も問われ得る。問題文のコマンドで系統を確定する | 1 |

### 0.4 直前チェックの順番（目安 3〜4 時間）

1. **第3章**（プライバシー・除外・補償）を表ごと暗記（40 分）
2. **第1章** のプラン比較・ポリシー・監査ログ・REST API・CLI（60 分）
3. **第4章** のデータフロー図と保持期間表（30 分）
4. **第2章** の責任ある AI 6 原則とリスク/軽減策（20 分）
5. **第5章** の 4S と zero/one/few-shot（20 分）
6. **第6章** のテスト・セキュリティ（15 分）
7. **第7章** のチェックリストで総復習、余裕があれば公式 Practice Assessment と試験サンドボックス（30 分）

> [!TIP] 試験当日の時間配分
> 100 分で 50〜65 問なら 1 問あたり約 1.5〜2 分。受験者報告では時間には余裕があるとされます。休憩後は前の問題に戻れない仕様のため、**休憩前に見直しを終える** こと。

### 0.5 本番に向けた学習のコツ（共有向け）

- 本番の難易度は公式 Practice Assessment より **はっきり高い** という受験者報告が複数あります。見出しや箇条書きの暗記だけでは不足しがちです
- 出題形式では **複数選択問題が約 1/3** を占めるという報告があります。「いくつ選べ」を読み落とさず、各選択肢の前提（プラン・ロール・面・新旧 CLI）を一つずつ確認すること
- 試験ガイドの項目に加え、**CLI の具体的な使い方**（インストール、サブコマンド、フラグ、提案後のメニュー、エイリアス）や、LLM / GitHub 運用の一般的な実務判断（提案をすぐ実行しない、説明してから実行する、最小権限、人間が検証する）も問われます
- 共有用の練習問題（オリジナル、10 問 × 5 セット）は別ファイル `gh-300-mock-exam.html` を参照してください。このガイド本文には問題・解答を含めていません

## 第1章 GitHub Copilot の機能を使用する
<!-- badge: 25–30% | 最重要 -->

### 1.0 重要度・配点

- 配点 **25–30%**（最大ドメイン）。小項目は「IDE」「CLI」「機能と能力」「組織全体の設定とポリシー」の 4 つ
- 日常ユーザーは IDE 操作では失点しにくい一方、**CLI（旧 `gh copilot` 拡張と現行の単体 `copilot` の区別を含む）の具体的な使い方・組織ポリシー・監査ログ・REST API** で失点しやすい

<!-- fig:surfaces -->
図解の要点: Copilot は「IDE」「CLI」「GitHub.com / Mobile（クラウド）」の 3 つの面で動き、管理では Enterprise → Organization → Repository の順にポリシーが下りてきます。コンテンツ除外とポリシーはすべての面にかかりますが、適用のされ方は面ごとに異なります。

### 1.1 プラン比較（Free / Student / Pro / Pro+ / Max / Business / Enterprise）

<!-- fig:planmatrix -->
図解の要点: 個人プランと組織プランの境目が試験の急所です。**コンテンツ除外・組織ポリシー管理・組織カスタム指示** は組織プラン（Business / Enterprise）だけ。著作権補償も組織プランだけです。

| プラン | 価格（2026-12 時点の公式 Docs） | 対象・特徴 |
|---|---|---|
| Copilot Free | 無料 | 組織から Copilot を付与されていない個人のみ。インライン補完は月 2,000 回まで。モデルは自動選択のみ |
| Copilot Student | 無料 | 認証済み学生。サードパーティエージェントは対象外 |
| Copilot Pro | 月 10 USD | 個人向け。教員・人気 OSS メンテナーは無料になる場合あり |
| Copilot Pro+ | 月 39 USD | Pro の全機能＋より多い利用枠、プレミアムモデル |
| Copilot Max [NEW] | 月 100 USD | Pro+ の全機能＋個人向け最大の利用枠 |
| Copilot Business | 1 席あたり月 19 USD | 組織向け。一元管理とポリシー制御 |
| Copilot Enterprise | 1 席あたり月 39 USD | **GitHub Enterprise Cloud** 向け。Business の全機能＋大きな利用枠と追加機能 |

| 機能 | Free | Pro / Pro+ / Max | Business | Enterprise |
|---|---|---|---|---|
| インライン補完・Next edit suggestions | ○（月 2,000 回） | ○ | ○ | ○ |
| Chat（IDE・GitHub.com・Mobile） | ○ | ○ | ○ | ○ |
| エージェントモード・MCP | ○ | ○ | ○ | ○ |
| Copilot in the cloud（クラウドエージェント） | × | ○ | ○ | ○ |
| Copilot コードレビュー | VS Code の「選択範囲のレビュー」のみ | ○ | ○ | ○ |
| リポジトリ・個人カスタム指示 / プロンプトファイル | ○ | ○ | ○ | ○ |
| 公開コード一致のブロック | ○ | ○ | ○ | ○ |
| **組織カスタム指示** | × | × | ○ | ○ |
| **コンテンツ除外** | × | × | ○ | ○ |
| **組織全体のポリシー管理** | × | × | ○ | ○ |
| PR サマリー | × | ○ | ○ | ○ |
| **著作権補償（IP indemnity）** | × | × | ○ | ○ |
| Copilot CLI / Copilot アプリ | ○ | ○ | ○ | ○ |

> [!TRAP] 課金モデルの新旧 [NEW]
> 公式 Docs は 2026 年に「**GitHub AI Credits**」（使用量ベース）へ移行しています（例: Pro は基本 1,000＋フレックス 500、Business は 1 ユーザーあたり月 1,900 クレジットを組織プールに加算、超過は 1 クレジット 0.01 USD）。一方、受験者からは「試験は旧来の **プレミアムリクエスト（PRU）** モデルのままだった」との報告があります。**「月ごとの利用枠があり、超過分は組織の予算・ポリシーで制御する」** という仕組みで答えられるようにし、細かな数値は問題文の前提に合わせて判断します。

> [!TRAP] Enterprise の前提
> Copilot Enterprise は **GitHub Enterprise Cloud** が前提です。Copilot は **GitHub Enterprise Server では現在利用できません**。「GHES で Copilot Enterprise を使う」は誤りの選択肢になります。

### 1.2 IDE で Copilot を使用する

頻出ポイント:

- **有効化**: IDE に拡張機能（プラグイン）を入れて GitHub アカウントでサインイン。組織の席が割り当てられていないと有料機能は使えない
- **トリガー方法の区別**:
  - インライン補完（ゴーストテキスト。Tab で確定、Esc で破棄）と Next edit suggestions（次に編集すべき場所の予測）
  - インラインチャット（エディター内で直接指示）とチャットビュー（会話形式）
  - エージェントモード（自律的に複数ステップを実行。ファイル編集・ターミナル実行・エラー修正の反復）
  - CLI（ターミナルから。1.3 節）
- **コメント駆動**: 自然言語コメントを書いてから補完を受けるのが基本形
- **コンテンツ除外（アプリの知識）**: IDE では除外対象ファイルで補完が出ず、ステータスアイコンで除外中と分かる。詳細は第3章

| 方法 | 向いている作業 | 典型的な問われ方 |
|---|---|---|
| インライン補完 | 書いている途中の続き・定型コード | 「入力中に最小の手間で続きを得る」 |
| インラインチャット | 選択範囲だけのその場修正 | 「この関数だけを書き換える」 |
| チャットビュー | 質問・説明・設計相談 | 「コードの意味を尋ねる」「/explain」 |
| Copilot Edits（編集モード） | 指定した複数ファイルへの一括変更 | 「変更対象を自分で指定して複数ファイルを編集」 |
| エージェントモード | 目的だけ伝えて計画〜実装〜検証を任せる | 「テストが通るまで自律的に反復」 |

### 1.3 GitHub Copilot のコマンドライン（2系統）

試験の「Use GitHub Copilot CLI」は、**現行の単体 CLI（`copilot`）** と、廃止済みの GitHub CLI 拡張 **「GitHub Copilot in the CLI」**（`gh copilot suggest` / `explain`）が混在して問われやすい領域です。問題文に出てくるコマンドを先に見て、どちらの系統かを確定してから答えます。

<!-- fig:cliflow -->
図解の要点: 左が試験でも問われやすい旧拡張、右が現行のエージェント型 CLI。旧拡張の `suggest` は自然言語 → ターゲット選択 → 提案表示 → メニューの順で進み、**既定ではコマンドを即実行しません**。

| 系統 | 公式名称 | 実体 | 主な用途 | 状態 |
|---|---|---|---|---|
| 旧 | GitHub Copilot in the CLI | GitHub CLI の拡張 `github/gh-copilot`（**単体バイナリではない**） | 自然言語からのコマンド提案（`suggest`）と既存コマンドの解説（`explain`） | **2025-10-25 に廃止**。ただし試験ではこの系統の操作が今も問われ得る |
| 新 | GitHub Copilot CLI | 単体コマンド `copilot`（npm / WinGet / Homebrew 等） | ターミナル上のエージェント。ファイル編集・コマンド実行・Issue / PR まで依頼できる | 現行。拡張の後継 |

最近の GitHub CLI では、`gh copilot` が **新 CLI のランチャー** になることがあります（例: `gh copilot -p "..."`）。試験で `suggest` / `explain` / `--target` / `ghcs` が出たら、旧拡張の話として読みます。

#### 試験でよく問われる：GitHub Copilot in the CLI（GitHub CLI 拡張）

頻出ポイント:

- **定義**: ターミナルでコマンドについて質問できる、GitHub CLI の拡張。チャットに近い対話で、シェル / Git / GitHub CLI のコマンドを提案・解説する
- **前提**:
  - 有効な Copilot サブスクリプション
  - GitHub CLI（`gh`）がインストールされている
  - `gh auth login`（必要なら `gh auth login --web`）で **GitHub CLI OAuth アプリ** として認証する。公式 README では **Classic / fine-grained PAT は非対応**。環境変数 `GITHUB_TOKEN` や `GH_TOKEN` が残っていると失敗することがあり、その場合は変数のクリアが必要
  - Business / Enterprise では、組織または Enterprise の **「Copilot in the CLI」ポリシー** が有効であること。無効だと使えない
- **インストールと更新**:

```bash
gh auth login
gh extension install github/gh-copilot
gh extension upgrade gh-copilot
```

  - 入れ直しに相当するのは `gh extension install github/gh-copilot --force`
  - `gh copilot --help` で `suggest` / `explain` / `alias` / `config` が見えれば、この拡張の系統です
- **主要サブコマンド**:

| コマンド | 役割 |
|---|---|
| `gh copilot suggest "..."` | 自然言語からコマンドを提案する。**既定では提案するだけで実行しない** |
| `gh copilot explain "..."` | 既存コマンドの意味と、各オプション・引数の解説 |
| `gh copilot alias -- bash` など | 公式エイリアス `ghcs` / `ghce` のシェル設定を標準出力へ生成する |
| `gh copilot config` | 実行確認の既定値や、任意アナリティクスなどを対話で設定する |

```bash
gh copilot suggest "Install and configure git lfs"
gh copilot explain 'git lfs migrate import --everything --include="*.gz,*.png,*.jar"'
```

- **`suggest` のターゲット（`-t` / `--target`）**:

| 値 | 対象 | 使い分けの目安 |
|---|---|---|
| `shell` | 汎用シェルコマンド | `find`、プロセス操作、パッケージ管理など |
| `git` | Git コマンド | ローカルリポジトリの操作（`git log`、`git rebase` など） |
| `gh` | GitHub CLI コマンド | GitHub.com 上の操作（`gh pr create`、`gh issue list` など） |

```bash
gh copilot suggest --target shell "list all files modified in the last 7 days"
gh copilot suggest -t git "show a compact commit log for the last 10 commits"
gh copilot suggest -t gh "list open pull requests in the current repo"
```

  - フラグを省略すると、「What kind of command can I help you with?」と聞かれ、3 種から選ぶ対話になる（公式ブログ）
  - **`git` と `gh` の取り違えは頻出ひっかけ**。ローカルの Git 操作を聞かれているのに `gh pr ...` を選ぶ、あるいはその逆は不正解になりやすい
- **提案後の対話メニュー**（公式の表示名）:
  - `Copy command to clipboard`（クリップボードへコピー）
  - `Explain command`（提案コマンドの解説）
  - `Execute command`（実行。次項の公式エイリアスが前提）
  - `Revise command`（追加の指示を出して提案を練り直す）
  - `Rate response`（応答の評価）
  - `Exit`（終了）
- **公式エイリアス（`ghcs` / `ghce`）**:

```bash
# bash
echo 'eval "$(gh copilot alias -- bash)"' >> ~/.bashrc
# zsh
echo 'eval "$(gh copilot alias -- zsh)"' >> ~/.zshrc
# PowerShell（公式の指定は pwsh）
# gh copilot alias -- pwsh の出力をプロファイルへ保存して読み込む
```

  - `ghcs` は `suggest`、`ghce` は `explain` の公式ショートカット
  - **自作の `alias ghcs='gh copilot suggest'` では不十分**。公式 Docs は、提案コマンドを Copilot に実行させるには、通常のシェル alias ではなく **`gh copilot alias` が生成する設定** を使うよう求めています。公式の `ghcs` は提案の実行とシェル履歴への追加をサポートします
  - `ghcs` で `Execute command` を選ぶと、実行前に確認が入る。確認の既定値は `gh copilot config` の **Default value for confirming command execution** で変更できる
  - 公式の alias 生成が対応するシェルは **`bash` / `zsh` / `pwsh`**。`fish` は公式ジェネレーター非対応（`unsupported shell: fish is not one of bash, pwsh, zsh`）
  - GitHub Next のテクニカルプレビューでは `??`（汎用シェル）、`git?`、`gh?` のような短いエイリアスが使われていました。GA（2024-03-21）以降の公式エイリアスは **`ghcs` / `ghce`** です。試験で古い形式が出ても、現行の公式エイリアスと役割を対応づけて判断します
- **設定（`gh copilot config`）**:
  - **Optional Usage Analytics**（任意の利用状況アナリティクス）。公式 README によると、このデータにクエリ（プロンプト）は含まれない。オプトイン / オプトアウトはいつでも変更できる
  - **Default value for confirming command execution**（上記の実行確認の既定）
  - 複数アカウント時は `--hostname` フラグ、または環境変数 `GH_HOST` でホストを指定できる
- **組織・Enterprise ポリシー**:
  - ポリシー名は **「Copilot in the CLI」**。Org / Enterprise の管理者が有効 / 無効を制御する
  - 2025-09-25 の公式 Changelog では、拡張の廃止に伴い、このポリシーが有効だった Enterprise では **自動的に無効化** され、管理者が新 CLI の許可を見直すと案内された
- **コンテンツ除外との関係**:
  - 現行のエージェント型 `copilot` は Business / Enterprise でコンテンツ除外を尊重する（公式 Docs。2026-09-02 に Copilot アプリと CLI で一般提供）
  - 旧拡張はコマンドの提案・解説が中心で、IDE のようにワークスペースのファイルを文脈として取り込む製品ではない。試験では、問題文がどの CLI を指しているかを先に確定する

> [!TRAP] 旧拡張で狙われる誤答パターン
> - 「`gh copilot` は単体のバイナリをインストールする」→ ×（GitHub CLI の **拡張機能**）
> - 「`gh copilot suggest` は提案と同時にコマンドを実行する」→ ×（**既定では提案のみ**。確認を挟む）
> - 「`--target git` と `--target gh` は同じ」→ ×（`git` はローカル Git、`gh` は GitHub CLI）
> - 「自分で作った alias でも提案コマンドを実行できる」→ ×（実行には公式の `gh copilot alias` が必要）
> - 「旧拡張は PAT で認証できる」→ ×（OAuth の `gh auth login`。PAT は非対応）
> - 「組織ポリシーが無効でも個人の席があれば CLI を使える」→ ×（「Copilot in the CLI」が無効だと使えない）

#### 現行：GitHub Copilot CLI（単体の `copilot`）

頻出ポイント:

- **定義**: ターミナルで動く **エージェント型** の Copilot。ローカルのファイル編集・コマンド実行・GitHub.com 上の作業（Issue・PR）まで自然言語で依頼できる。旧拡張（提案と解説が中心）の後継
- **前提**: 有効な Copilot サブスクリプション（自前のモデルプロバイダーを使う場合等を除く）。組織 / Enterprise が CLI ポリシーを無効にしていると使えない
- **インストール**:

```bash
npm install -g @github/copilot          # 全OS（Node.js 22 以上）
winget install GitHub.Copilot           # Windows
brew install --cask copilot-cli         # macOS / Linux
curl -fsSL https://gh.io/copilot-install | bash   # macOS / Linux
```

- **認証**: 初回起動で `/login`。または **Copilot Requests** 権限付きの fine-grained PAT（個人アカウント所有のみ）を環境変数 `COPILOT_GITHUB_TOKEN` → `GH_TOKEN` → `GITHUB_TOKEN` の優先順で参照
- **2 つの使い方**:
  - 対話型: `copilot` で起動。**Shift+Tab** で通常モードと **プランモード**（実装前に計画を作る）を切り替え
  - プログラム型: `copilot -p "..."` で 1 回実行して終了（スクリプト・CI 向け）
- **ツール承認**:

```bash
copilot -p "直近のコミットを要約" --allow-tool='shell(git)'
copilot --allow-all-tools --deny-tool='shell(rm)' --deny-tool='shell(git push)'
```

- **主なスラッシュコマンド**: `/model`（モデル選択）、`/mcp`（MCP 管理）、`/plan`、`/delegate`（リモートで PR を作るクラウドエージェントへ委任）、`/review`、`/compact`（履歴要約でコンテキスト節約）、`/context`、`/resume`、`/usage`、`/init`（カスタム指示を初期化）、`/fleet`（サブエージェント並列実行）
- **セッション**: セッション単位で会話・承認が保持され、`/resume` で再開できる

> [!TRAP] 承認オプションの優先順位
> `--deny-tool` は `--allow-all-tools` と `--allow-tool` より **優先** されます。「全部許可しつつ `git push` だけ禁止」にする指定は `--allow-all-tools --deny-tool='shell(git push)'` です。`--allow-all-tools` を付けると **自分と同じ権限でファイル変更・任意コマンド実行が承認なしで行われる** ため、サンドボックスや VM での実行が推奨です。

> [!TRAP] 信頼済みディレクトリ
> CLI は起動ディレクトリ以下を信頼してよいか確認します。信頼できない実行ファイルや機密データがあるディレクトリで起動しないこと。権限のスコープは **ヒューリスティックで、外側のファイル保護は保証されない** と明記されています。

> [!TRAP] 新旧 CLI の混同
> 旧拡張は **2025-10-25 に廃止** され、後継は単体の `copilot` です。一方で試験では旧拡張の操作（`suggest` / `explain` / `--target` / `ghcs`）が今も問われ得ます。**旧: GitHub CLI の拡張で、コマンドの提案と説明が中心。新: 単体の `copilot` で、エージェントとして実行まで行う**。問題文のコマンドと前提に合う方を選びます。

### 1.4 機能と能力（エージェント・レビュー・Spaces・Spark・指示ファイル）

#### エージェントモード / Copilot Edits / MCP / エージェントセッション / サブエージェント

- **エージェントモード**: 目標を与えると、関連ファイルの特定・編集・ターミナルコマンド実行、エラーを見た再修正を自律的に繰り返す。破壊的な操作は承認を求める
- **Copilot Edits**: 対象ファイルを指定して、複数ファイルにまたがる変更を差分として提示。人がレビューして適用
- **MCP（Model Context Protocol）**: 外部ツールやデータ（Issue トラッカー、DB、社内 API など）を Copilot に接続するオープンプロトコル。GitHub MCP サーバーを使えば IDE から Spaces などにアクセスできる。組織は「MCP servers in Copilot」ポリシーで制御
- **エージェントセッション**: ローカル・クラウドで動くエージェント作業を一覧・再開・委任する単位
- **サブエージェント**: 調査やサブタスクを **別コンテキスト** で実行させ、結果だけを親に返すことで **メインのコンテキストを節約** する（CLI では `/fleet` で並列化）

#### Copilot コードレビュー

- PR のレビュアーに Copilot を指定、または IDE で選択範囲・変更をレビュー
- リポジトリのカスタム指示・エージェント指示・スキルを **head ブランチ（変更側）から読む**
- **モデル切り替えは不可**（専用に調整された構成）
- [NEW] レビュー強度（Lite / Balanced（既定）/ Max）。強度が高いほど消費が増える
- 除外されたファイルはレビューされない

> [!TRAP] コードレビューと承認
> 既定では Copilot のレビューは **必須承認（required approvals）にカウントされません**。[NEW] リポジトリ・組織・Enterprise の設定で「Copilot approvals」を有効にした場合のみ承認として扱われ、承認後に新しいコミットが push されると承認は取り消されます。旧来の試験知識「Copilot は常に Comment のみ」と新仕様の両方を押さえます。

#### Spaces / Spark / PR サマリー

| 機能 | 何をするか | 押さえどころ |
|---|---|---|
| **Copilot Spaces** | リポジトリ・コード・PR・Issue・メモ・画像・ファイルをまとめ、そのコンテキストに基づいて Chat で回答させる | Free を含む **全ライセンスで作成可能**。個人所有は公開・特定ユーザー・非公開、Org 所有は admin/editor/viewer で共有。GitHub ソースは自動で最新化。IDE からは GitHub MCP サーバー経由 |
| **GitHub Spark** | 自然言語でマイクロアプリを作成・公開 | [NEW] 2026-08-04 に新規受付停止、**2026-08-31 に github.com 版終了**（公開済みアプリは動作継続）。Skills measured には残っているため概念は押さえる |
| **PR サマリー** | PR の説明文を変更内容から自動生成 | Free 以外の有料・組織プランで利用可。生成内容は人が確認 |

#### カスタム指示ファイルとプロンプトファイル

| 種類 | 置き場所 | 適用 |
|---|---|---|
| リポジトリ全体の指示 | `.github/copilot-instructions.md` | 自動で全リクエストに付与 |
| パス別の指示 | `.github/instructions/NAME.instructions.md`（frontmatter の `applyTo` に glob） | 一致するファイルの作業時に自動付与 |
| エージェント指示 | `AGENTS.md`（どこにでも置け、**最も近いもの** が優先）、またはルートの `CLAUDE.md` / `GEMINI.md` | エージェント作業時 |
| 個人の指示 | GitHub.com の個人設定（CLI 等はローカルファイル） | 自分の会話 |
| 組織の指示 | Org 設定（**Business/Enterprise のみ**） | GitHub.com のクラウドセッションとコードレビュー。**ローカルのクライアントでは未対応** |
| プロンプトファイル | `.github/prompts/NAME.prompt.md` | **明示的に呼び出したときだけ**（再利用テンプレート） |

```markdown
---
applyTo: "**/*.ts,**/*.tsx"
---
React コンポーネントは関数コンポーネントで書き、props には型を付ける。
```

> [!TRAP] 指示ファイルとプロンプトファイルの違い
> カスタム指示は **スコープ内で自動適用**、プロンプトファイルは **その都度呼び出す** 再利用テンプレートです。「チーム全員に毎回同じレビュー基準を自動適用したい」→ 指示ファイル。「よく使う依頼文を一貫した形で再利用したい」→ プロンプトファイル。

> [!TRAP] GitHub.com Chat での指示の優先順位
> 高い順に **個人の指示 → リポジトリの指示（パス別 → リポジトリ全体 → エージェント指示）→ 組織の指示**。VS Code・Visual Studio・CLI などは該当ファイルを **結合** し、一般的な優先順位は定義されていません。

#### Copilot Chat の制限・オプション・フィードバック・コマンド

- **参加者（@）**: `@github`、`@terminal`、`@vscode`、`@azure`（プレビュー）など
- **スラッシュコマンド**: `/explain`、`/fix`、`/tests`、`/doc`、`/new`、`/clear`、`/help`、`/fixTestFailure`、`/optimize`（Visual Studio）、`/simplify`（JetBrains 等）。利用できるコマンドは環境で異なり `/` で一覧表示
- **チャット変数（#）**: `#file`、`#selection`、`#function`、`#class`、`#block`、`#project`、`#sym` などで文脈を明示的に追加
- **制限**: コンテキストウィンドウに上限があり、長い履歴は不利。回答は誤り得る。レート制限・利用枠がある
- **フィードバック**: 回答への 👍 / 👎 とコメント。改善に使われる
- **一貫性**: プロンプトファイルを再利用して同じ形式の回答を得る

### 1.5 組織全体の設定とポリシー

<!-- fig:policy -->
図解の要点: Enterprise オーナーは各ポリシーを「有効 / 無効 / ポリシーなし（Org に委任）」で決めます。委任した結果、ユーザーが複数の Org から席を得ていて設定が食い違う場合、**多くは最も緩い設定** が、**機微な設定だけは最も厳しい設定** が適用されます。

- **ポリシー管理**: 機能（Chat、エージェントモード、CLI、クラウドエージェント、コードレビュー、MCP、Web 検索、プレビュー機能）、モデル、公開コード一致、**IDE と github.com での機能提供可否** を Org/Enterprise 単位で制御
- **コードレビューのポリシー**: Copilot コードレビューの有効化、ライセンスのないメンバーへのコードレビュー許可、利用課金の許可
- **席の割り当て**: 全メンバー / 選択したチーム / 選択したユーザー

| 状況 | 適用される設定 |
|---|---|
| 複数 Org から席: Chat in IDE・エージェントモード・CLI・クラウド・コードレビュー・MCP・Web 検索など | **最も緩い（いずれかの Org が有効なら有効）** |
| 複数 Org から席: **公開コード一致（Suggestions matching public code）**・**Copilot Metrics API**・ライセンスなしメンバーのコードレビュー | **最も厳しい（いずれかが無効なら無効）** |
| 複数 **Enterprise** から席 | 原則 **最も厳しい**（AI クレジットの有料利用・Spark は例外） |

#### 監査ログ（Audit log）

- 記録されるもの: **プランの変更（設定・ポリシーの変更、ライセンスの付与・剥奪）** と **GitHub Web 上のエージェント活動**
- 記録されないもの: **ローカルで送ったプロンプトなどクライアントのセッションデータ**（必要ならフック等で独自に収集）
- 検索: `action:copilot`（Copilot 関連すべて）、例 `action:copilot.cfb_seat_assignment_created`（新規ユーザーへの席割り当て）、エージェント活動は `actor:Copilot`
- 保持: **180 日**。長期保存は SIEM へのストリーミングを推奨

#### REST API による席（サブスクリプション）管理

| メソッド / パス | 用途 |
|---|---|
| `GET /orgs/{org}/copilot/billing` | Org の席数内訳と機能ポリシーを取得 |
| `GET /orgs/{org}/copilot/billing/seats` | 席の割り当て一覧 |
| `POST /orgs/{org}/copilot/billing/selected_teams` | チームに席を付与 |
| `DELETE /orgs/{org}/copilot/billing/selected_teams` | チームの席を取り消し |
| `POST /orgs/{org}/copilot/billing/selected_users` | ユーザーに席を付与（購入） |
| `DELETE /orgs/{org}/copilot/billing/selected_users` | ユーザーの席を「**pending cancellation**」にする |
| `GET /orgs/{org}/members/{username}/copilot` | 特定メンバーの席の詳細 |

> [!TRAP] REST API の細部
> - 操作できるのは **Org オーナー**。classic PAT / OAuth のスコープは `manage_billing:copilot` または `admin:org`（参照系は `read:org` も可）
> - 席の付与には、Org が Business/Enterprise を契約し **公開コード一致ポリシーを設定済み** であることが必要
> - 席を取り消してもアクセスは即時には失われず、**現在の請求期間の終わり** に失う（チーム経由で席がある場合は継続）

### 1.6 ひっかけ注意（第1章まとめ）

> [!TRAP] 第1章で狙われる誤答パターン
> - 「Free でもコンテンツ除外・組織ポリシーが使える」→ ×（組織プランのみ）
> - 「Copilot Enterprise は GHES で使える」→ ×（GitHub Enterprise Cloud が前提）
> - 「監査ログでユーザーのプロンプト内容を確認できる」→ ×
> - 「`--allow-all-tools` を付ければ `--deny-tool` は無視される」→ ×（deny が優先）
> - 「`gh copilot suggest` は提案と同時に実行する」→ ×（既定は提案のみ。実行は公式 `ghcs` と確認）
> - 「`--target git` と `--target gh` は同じ対象」→ ×
> - 「プロンプトファイルは自動で全リクエストに付く」→ ×（呼び出し時のみ）
> - 「組織カスタム指示は VS Code のローカルチャットにも適用される」→ ×（クラウドセッションとコードレビュー）
> - 「REST API で席を外すと即座に使えなくなる」→ ×（請求期間の終わりまで）

## 第2章 GitHub Copilot を責任を持って使用する
<!-- badge: 15–20% | 重要 -->

### 2.0 重要度・配点

- 配点 **15–20%**。定義の暗記より **シナリオ問題**（「この状況で開発者が取るべき行動は？」）が中心
- 小項目: 責任ある AI の原則を理解する／AI ツールの検証と運用

### 2.1 頻出ポイント

- **Microsoft の責任ある AI 6 原則**（GitHub も準拠）: **公平性（Fairness）**、**信頼性と安全性（Reliability and safety）**、**プライバシーとセキュリティ（Privacy and security）**、**包括性（Inclusiveness）**、**透明性（Transparency）**、**説明責任（Accountability）**
- **生成 AI のリスクと制限**: 誤った内容のもっともらしい生成（ハルシネーション）、学習データ由来のバイアス、古い知識、セキュリティ上脆弱なコード、公開コードとの一致（ライセンス問題）、過度な依存（スキル低下）、プライバシー情報の混入
- **検証の必要性**: Copilot は開発者の判断を **置き換えるものではない**。提案の正確性・安全性・適切さを確認する責任は **ユーザー** にある
- **責任ある運用**: レビュー、テスト、コードスキャン、セキュリティテストなど既存の品質プロセスを Copilot の出力にも **そのまま適用**。生成コードを **レビュー前に自動コンパイル・自動実行しない**
- **フィードバック**: 不適切な出力には 👎 や報告でフィードバックし、改善ループに参加

<!-- fig:rai -->
図解の要点: 「生成 → 理解 → 検証（テスト・スキャン・レビュー）→ 採用 or 修正・破棄 → フィードバック」の人間中心ループ。どの段でも最終責任は人間（説明責任）にあります。

### 2.2 比較表: リスクと軽減策

| リスク・害 | 具体例 | 軽減策 | 関連原則 |
|---|---|---|---|
| ハルシネーション | 存在しない API・ライブラリを提案 | ドキュメント照合、テスト、レビュー | 信頼性と安全性 |
| バイアス | 特定の言語・スタイル・属性に偏った出力 | 多様な観点でのレビュー、指示で基準を明示 | 公平性・包括性 |
| セキュリティ脆弱性 | SQL インジェクション、ハードコードされた秘密情報 | コードスキャン、セキュリティレビュー、シークレットスキャン | プライバシーとセキュリティ |
| 公開コード一致・ライセンス | ライセンス付きコードと酷似 | 公開コード一致のブロック、コード参照でライセンス確認 | 説明責任・透明性 |
| 過度な依存 | 理解せずに受け入れる | 説明を求める（/explain）、ペアレビュー、学習目的の利用 | 説明責任 |
| 個人情報の混入 | 実在の個人データをサンプルに使用 | 合成データ、コンテンツ除外、秘密情報をプロンプトに入れない | プライバシーとセキュリティ |
| 透明性の欠如 | AI 生成物であることを隠す | AI 利用の明示、出典・参照の確認 | 透明性 |

### 2.3 ひっかけ注意

> [!TRAP] 責任ある AI で狙われる誤答パターン
> - 「Copilot はフィルターがあるので出力は安全・正確と見なせる」→ ×（フィルターは軽減策で、検証責任は残る）
> - 「テストが通れば Copilot の提案はレビュー不要」→ ×（セキュリティ・ライセンス・保守性は別途確認）
> - 「公開コードに一致したら必ず著作権侵害」→ ×（一致は侵害を意味しない。使うか・帰属表示するかはユーザーが判断）
> - 「品質問題は 👎 を押せば Copilot が自動で直す」→ ×（フィードバックは改善用。目の前のコードは自分で直す）
> - 6 原則に「効率性」「収益性」「自律性」は **含まれない**

## 第3章 プライバシー・コンテンツ除外・セーフガードを構成する
<!-- badge: 10–15% | ひっかけ最多 -->

### 3.0 重要度・配点

- 配点 **10–15%** だが、第1章（ポリシー）・第4章（データ）と重なり、**実質の出題量はもっと多い**
- 小項目: プライバシー設定と除外の管理（除外とエディター設定、出力の所有権と制限）／セーフガードの適用とトラブルシューティング（公開コード一致フィルター、提案と除外の問題解決）[NEW: 8/7 版で軽微変更]

### 3.1 コンテンツ除外（Content exclusion）

<!-- fig:exclusion -->
図解の要点: 除外の設定者は 3 階層（リポジトリ管理者・Org オーナー・Enterprise オーナー）。除外されたファイルは「補完が出ない」「他ファイルの補完の文脈にならない」「Chat の回答に使われない」「コードレビューされない」。ただし IDE が間接的に渡す型情報などの利用は防げません。

頻出ポイント:

- **対象プラン**: **Copilot Business / Enterprise のみ**
- **設定できる人**: リポジトリ管理者（自分が管理する Org 所有リポジトリ）、Org オーナー（Org から席を得たユーザーに適用）、Enterprise オーナー
- **効果**: 除外ファイルでインライン補完が出ない／他ファイルの補完に使われない／Chat の回答に使われない／Copilot コードレビューの対象外
- **CLI・クラウドエージェント**: Business/Enterprise では CLI もコンテンツ除外を尊重。エージェントは Copilot のツール経由のアクセスを防ぎ、コマンド中の判別可能なパスもチェックするが、**間接的なファイルアクセスは検出できない場合がある**
- **設定の書き方**

```yaml
# リポジトリ設定（Settings → Copilot → Content exclusion）
- "/src/some-dir/kernel.rs"   # 特定ファイル（先頭 / はリポジトリルート）
- "secrets.json"              # どこにあっても一致
- "*.cfg"                     # 拡張子で一致
- "/scripts/**"               # ディレクトリ以下すべて
```

```yaml
# Org 設定: リポジトリ参照ごとにパスを指定（GitHub 以外のリポジトリも可）
"*":
  - "**/.env"                 # すべてのリポジトリ・非 Git も含む
octo-repo:
  - "/src/some-dir/kernel.rs"
https://gitlab.com/gitlab-org/gitlab-runner.git:
  - "/main_test.go"
```

- **反映**: IDE では最大 **30 分**。待てない場合は IDE で除外設定を手動リロード
- **送信データ**: 除外設定を受け取るため、クライアントは **現在のリポジトリ URL** を送信（ログには残らない）

> [!TRAP] コンテンツ除外の限界（最頻出）
> - **セキュリティ境界ではない**（OS の権限やアクセス制御の代わりにならない）
> - IDE が間接的に提供する **型情報・ホバー定義・ビルド設定** などの意味情報は使われ得る
> - **シンボリックリンク** と **リモートファイルシステム** 上のリポジトリには現在適用されない
> - **サードパーティの MCP サーバーやクライアント** が尊重する保証はない
> - 個人プラン（Free/Pro/Pro+/Max）では **使えない**

### 3.2 公開コード一致フィルターとコード参照

- **ブロック（Block）**: 提案と周辺約 **150 文字** を GitHub 上の公開コードと照合し、一致・近似一致なら **提案を表示しない**（Trust Center の表現では **65 lexemes 以上、平均 150 文字**）
- **許可（Allow）＋コード参照（code referencing）**: 一致したコードの **リポジトリ URL とライセンス情報** を表示。IDE では一致した提案を受け入れた際に記録され、**受け入れて未変更のもの** が対象
- 公開コードとの一致は提案の **1% 未満**
- 公開コードインデックスに **プライベートリポジトリや GitHub 外のコードは含まれない**。定期更新のため最新コードを含まない場合がある
- 個人ユーザーは GitHub の Copilot 設定で Allow/Block を選択。**Org から席を割り当てられたユーザーは個人設定で変更できない**（組織ポリシーに従う）

### 3.3 出力の所有権と著作権補償（IP indemnity）

| 項目 | 個人プラン（Free/Pro/Pro+/Max） | Business / Enterprise |
|---|---|---|
| 適用規約 | GitHub 利用規約・プライバシーステートメント | GitHub Customer Agreement / Generative AI Services Terms（Microsoft 経由購入は Microsoft Product Terms） |
| 著作権補償 | **なし** | **あり**（**未改変の出力**が対象） |
| 補償の条件 | — | [NEW] 2026-04-03 以降、**追加の必須緩和策なし**。重複検出フィルターは必須ではなく任意 |
| 出力の採否・帰属表示 | ユーザーが判断 | ユーザーが判断 |

> [!TRAP] 著作権補償の新旧 [NEW]
> 旧来の定番知識は「補償を受けるには **公開コード一致フィルター（重複検出）を有効化** する」でした。Microsoft の Customer Copyright Commitment は **2026-04-03 から GitHub 製品については追加の必須緩和策なし（フィルターは不要）** に変わっています。試験が旧版のままなら旧来の答えを求められる可能性があるため、**問題文の前提（どの時点の条件か）に合わせて選ぶ** こと。変わらない点は「**組織プランのみ**」「**未改変の出力**が対象」です。

> [!TRAP] 所有権
> Copilot の提案を採用するかどうか、帰属表示やライセンス遵守をどうするかは **ユーザーの責任** です。公開コードとの一致は必ずしも著作権侵害ではありません。

### 3.4 エディター設定とトラブルシューティング

| 症状 | まず確認すること |
|---|---|
| 特定のファイルだけ補完が出ない | コンテンツ除外の対象か（ステータスアイコン）、言語ごとの有効/無効設定 |
| 除外したのにまだ補完が出る | 反映待ち（最大 30 分）→ 手動リロード、シンボリックリンク/リモート FS ではないか |
| 提案がまったく出ない | サインイン状態、席の割り当て、組織ポリシー、ネットワーク/プロキシ、拡張機能の更新 |
| 期待した提案が出ない | 公開コード一致でブロックされていないか、文脈（開いているファイル・コメント）が十分か |
| Chat で機能が使えない | 組織ポリシー（Chat・エージェントモード・MCP 等）が無効になっていないか |

### 3.5 ひっかけ注意

> [!TRAP] 第3章で狙われる誤答パターン
> - 「個人の Pro でリポジトリのコンテンツ除外を設定」→ ×
> - 「除外すれば Copilot はそのファイルの情報を一切使わない」→ ×（間接的な意味情報は残り得る）
> - 「除外設定の変更は保存した瞬間に全 IDE に反映」→ ×（最大 30 分）
> - 「フィルターはプライベートリポジトリのコードとも照合」→ ×（公開コードのみ）
> - 「Org の席を持つ開発者が個人設定で公開コード一致を Allow にできる」→ ×

## 第4章 GitHub Copilot のデータとアーキテクチャを理解する
<!-- badge: 10–15% | 重要 -->

### 4.0 重要度・配点

- 配点 **10–15%**。小項目: データの処理とフロー（利用・フロー・共有、入力処理とプロンプト構築、プロキシのフィルターと後処理）／ライフサイクルと制限（提案のライフサイクル、LLM と Copilot の制限）

### 4.1 提案のライフサイクル（データフロー）

<!-- fig:dataflow -->
図解の要点: 往路は「HTTPS 送信と文脈収集 → プロキシ → 有害コンテンツフィルター → LLM」、復路は「有害コンテンツフィルター → 品質・セキュリティチェック → 公開コード一致（任意）→ 配信とフィードバック」。チェックに通らない応答は **切り詰めまたは破棄** されます。

**往路（Inbound）**

1. **安全な送信と文脈収集**: プロンプトは **HTTPS** で送信。同時に、カーソル前後のコード、ファイル名と種類、**隣接して開いているタブ**、プロジェクト構造とパス、言語・フレームワークの情報を収集し、**FIM（Fill-in-the-Middle）** で前後の文脈を考慮してプロンプトを構築
2. **プロキシフィルター**: **GitHub 所有の Microsoft Azure テナント** 上のプロキシがトラフィックを検査し、プロンプトハッキングやモデルの内部を引き出そうとする操作をブロック
3. **有害コンテンツフィルター（Toxicity filtering）**: ヘイトスピーチや不適切な内容、**個人データ**（氏名・住所・ID 番号など）を除外
4. **LLM によるコード生成**

**復路（Outbound）**

5. **後処理と応答の検証**: 有害コンテンツを除去し、プロキシが **コード品質（XSS や SQL インジェクションなど一般的なバグ・脆弱性）** をチェック。管理者が有効にしていれば **公開コード一致（約 150 文字超）** もブロック。不合格の部分は **切り詰めまたは破棄**
6. **配信とフィードバックループ**: 合格した応答だけを表示。受け入れ・修正・却下がフィードバックになる
7. 以降のプロンプトでも繰り返す

### 4.2 データの保持・学習利用（比較表）

<!-- fig:retention -->
図解の要点: 保持期間は「どの面から使ったか」で決まり、学習利用は「どのプランか」で決まります。2 つの軸を混同しないこと。

| データ（Business / Enterprise の既定） | IDE の Chat・補完 | その他（GitHub.com・Mobile など） |
|---|---|---|
| プロンプトと提案 | **保持しない** | **28 日** 保持 |
| ユーザーエンゲージメントデータ（受け入れ/却下、エラー、利用状況など、仮名化） | 2 年 | 2 年 |
| フィードバックデータ | 目的に必要な期間 | 目的に必要な期間 |

| 学習への利用 | Free / Pro / Pro+ / Max | Business / Enterprise |
|---|---|---|
| GitHub の AI モデル学習に使われるか | [NEW] 2026-04-24 以降、**使われ得る（設定でオプトアウト可）** | **使われない**（データ保護契約で保護） |
| オプトアウト | GitHub の Copilot 設定で「Allow GitHub to use my data for AI model training」を Disabled | 該当設定は表示されない |

> [!TRAP] 保持期間の細部（要確認あり）
> GitHub.com / Mobile / CLI が「その他」として 28 日保持になる理由は、**スレッド履歴を使って会話を継続するため** です。なお Copilot CLI は、Trust Center の FAQ では「その他」（28 日）側に含まれる一方、Microsoft Learn の学習モジュールでは「保持しない」側に含まれており、表記が一致しません（**要確認**）。試験では **「IDE は保持しない／GitHub.com・Mobile は 28 日」** を軸に判断するのが安全です。

> [!TRAP] Learn の古い数値
> Microsoft Learn の学習モジュールには「Copilot Chat のコンテキストウィンドウは 4k トークン」「200〜500 行程度」といった古い記述が残っています。現在のモデルとは異なりますが、試験では **「コンテキストウィンドウには上限がある → 大きな問題は分割し、関連コードだけを渡す」** という考え方が問われると理解しておきます。

### 4.3 LLM と Copilot の制限

| 制限 | 内容 | 試験での正しい対応 |
|---|---|---|
| コンテキストウィンドウ | 一度に扱える入力量に上限 | 問題を小さく分ける、関連ファイルだけ開く・指定する |
| 確率的生成 | 同じ入力でも出力が変わる、もっともらしい誤り | 検証・テスト・反復 |
| 知識の鮮度 | 学習データ以降の情報を知らない | 公式ドキュメント確認、Web 検索や MCP で補う |
| 言語による品質差 | 学習データの量で品質が変わる（例: JavaScript は高品質、マイナー言語は低め） | 重要部分ほど丁寧にレビュー |
| バイアス | 学習データの偏りを反映 | 多様な観点でレビュー |
| 公開コードとの一致 | まれに学習データと一致 | フィルター / コード参照 |
| 範囲の限定 | 複雑な構造や特殊な言語は苦手 | タスク分割、例示（few-shot） |

### 4.4 ひっかけ注意

> [!TRAP] 第4章で狙われる誤答パターン
> - 「プロンプトは OpenAI のサーバーに直接送られる」→ ×（GitHub 所有の Azure テナントのプロキシを経由）
> - 「Business の IDE チャット履歴は 28 日保存される」→ ×（IDE は保持しない）
> - 「Business のデータもオプトアウトしないと学習に使われる」→ ×（使われない）
> - 「後処理で問題が見つかったら Copilot が自動修正して返す」→ ×（切り詰めまたは破棄）
> - 「Copilot は開いていないファイルも常にすべて読む」→ ×（基本はカーソル周辺・開いているタブ等。リポジトリのインデックスなどは機能・設定次第）

## 第5章 プロンプトエンジニアリングとコンテキスト作成を適用する
<!-- badge: 10–15% | 重要 -->

### 5.0 重要度・配点

- 配点 **10–15%**。日常ユーザーが感覚でやっていることに **名前を付けて問う** 分野。用語の対応を確実に

### 5.1 頻出ポイント

<!-- fig:prompt -->
図解の要点: 4S（Single / Specific / Short / Surround）が土台。その上に「例の数」で zero-shot → one-shot → few-shot、そして複雑な作業はチェーン（段階的）プロンプトで分割します。

- **プロンプトの構造**: 目的（何をしたいか）＋ 文脈（対象コード・制約・環境）＋ 期待する出力（形式・例）
- **4S の原則**:
  - **Single**: 1 つのプロンプトで 1 つの明確なタスク
  - **Specific**: 明示的で詳細な指示
  - **Short**: 具体的でありつつ簡潔に
  - **Surround**: 説明的なファイル名を付ける、関連ファイルを開いておくなど **周辺の文脈** を整える
- **文脈の決まり方**: カーソル前後のコード、ファイル名・言語、開いているタブ、コメント、import、選択範囲、`#file` などの明示的な参照、チャット履歴、カスタム指示
- **zero-shot / one-shot / few-shot**: 例なしで依頼 / 例を 1 つ示す / 複数の例でパターンを示す
- **ベストプラクティス**: 一般的な説明から始めて具体的な要件を足す、例を示す、複雑なタスクは分割する、曖昧さを避ける（「これ」「あれ」を使わない）、関連コードを示す、**反復して改善する**（最初の出力を土台に詳細を追加）
- **チャット履歴の使い方**: 履歴は次の回答の文脈になる。話題が変わったら **新しいスレッド（/clear・/new）** にし、無関係なやり取りは削除する。長すぎる履歴は非効率でコストもかかる
- **ロールプロンプト**: 「あなたはセキュリティ専門家として」など役割を与えて観点を揃える（受験者報告で出題例あり）

### 5.2 比較表

| 手法 | 例の数 | 向いている場面 | 例 |
|---|---|---|---|
| zero-shot | 0 | 一般的なパターン（温度変換など） | 「摂氏を華氏に変換する関数」 |
| one-shot | 1 | 既存の書き方に合わせたい | 既存の変換関数を 1 つ見せて「同じ形で km→mile」 |
| few-shot | 複数 | 複数パターン・エッジケースを含む実装 | 朝・昼・夜の挨拶例を複数示してから依頼 |
| チェーンプロンプト | — | 段階的な機能追加 | 実装 → エラー処理 → テスト → ドキュメント |

```python
# few-shot の例: 例を並べてから依頼する
# 入力: "2026-01-05" -> 出力: "Jan 5, 2026"
# 入力: "2026-12-31" -> 出力: "Dec 31, 2026"
# 上の形式で日付文字列を変換する関数 format_date を書く
def format_date(s: str) -> str:
```

### 5.3 ひっかけ注意

> [!TRAP] 第5章で狙われる誤答パターン
> - 「できるだけ多くの要件を 1 つのプロンプトに詰め込む」→ ×（Single 違反。分割する）
> - 「few-shot はモデルを再学習（ファインチューニング）させる」→ ×（プロンプト内の例示であって学習ではない）
> - 「関係ないファイルも全部開いておくと精度が上がる」→ ×（関連ファイルに絞る）
> - 「結果が悪ければ毎回まったく新しいプロンプトで最初からやり直す」→ ×（基本は詳細を足して反復）
> - 「チャット履歴は長いほど回答がよくなる」→ ×（無関係な履歴はノイズ）

## 第6章 GitHub Copilot で開発者の生産性を向上させる
<!-- badge: 10–15% | 重要 -->

### 6.0 重要度・配点

- 配点 **10–15%**。小項目: 生産性とコード品質の向上／テストとセキュリティのサポート
- 日常ユーザーには最も易しい分野。**「どのコマンド・どのアプローチが最適か」** の選択で取りこぼさない

### 6.1 頻出ポイント

<!-- fig:testflow -->
図解の要点: テスト生成は「対象を選ぶ → /tests で生成 → エッジケースとアサーションを追加 → 実行して失敗を /fix または /fixTestFailure → 人がカバレッジと意図を確認」。最後の確認は人間の責任です。

- **コード生成・リファクタリング・ドキュメント**: コメントからの生成、`/doc` でドキュメントコメント、`/explain` で既存コードの理解、リファクタリングの提案
- **学習の加速とコンテキストスイッチの削減**: 新しい言語・フレームワークの学習、IDE 内で質問を完結させてブラウザ検索を減らす
- **サンプルデータの生成**: テスト用の合成データ（実在の個人情報を使わない）、モック・フィクスチャ
- **レガシーコードのモダナイズ**: 古い言語・フレームワークからの変換、理解のための説明生成。**先に既存動作のテストを作ってから** 置き換えると安全
- **テスト**:
  - 単体テスト（関数単位）と統合テスト（コンポーネント間連携）の生成
  - **エッジケース**（空・null・境界値・異常値・大きな入力）の洗い出しと **アサーション** の記述
  - 生成したテストも誤り得るので、実行して確認し、テストの意図をレビュー
- **セキュリティと性能**: 脆弱性の指摘と修正提案（入力検証、パラメータ化クエリ、秘密情報のハードコード除去）、性能改善の提案（Visual Studio では `/optimize`）。CLI の `/security-review`、`/review`

### 6.2 比較表: 目的別の使い分け

| 目的 | 最適な手段 |
|---|---|
| 既存コードの理解 | `/explain`、チャットで質問 |
| ドキュメントコメント追加 | `/doc` |
| 単体テストの生成 | `/tests` |
| 失敗しているテストの修正 | `/fixTestFailure`、`/fix` |
| バグ修正 | `/fix` |
| 性能改善 | `/optimize`（Visual Studio）、チャットで改善案 |
| 複数ファイルにまたがる大きな変更 | Copilot Edits / エージェントモード |
| PR の説明文作成 | PR サマリー |
| 現在の変更のセキュリティ確認 | Copilot コードレビュー、CLI の `/security-review` |

### 6.3 ひっかけ注意

> [!TRAP] 第6章で狙われる誤答パターン
> - 「Copilot が生成したテストは正しいのでそのままマージ」→ ×（実行と意図の確認が必要）
> - 「サンプルデータは本番の顧客データをプロンプトに貼って似せる」→ ×（合成データを使う。機密データを入れない）
> - 「レガシー変換は一括で置き換えてからテストを書く」→ ×（既存動作のテストを先に）
> - 「セキュリティ修正の提案があればコードスキャンは不要」→ ×（既存のセキュリティプロセスを継続）

## 第7章 直前チェックリスト
<!-- badge: 総復習 | 前日〜当日 -->

### 7.1 試験直前の総復習

- [ ] 6 ドメインの配点を言える（機能 25–30 / 責任ある AI 15–20 / 残り 4 つが 10–15）
- [ ] コンテンツ除外は **Business/Enterprise のみ**、設定者は **リポジトリ管理者・Org オーナー・Enterprise オーナー**
- [ ] 除外の効果 4 つ（補完なし・他ファイルの文脈にならない・Chat に使われない・レビュー対象外）
- [ ] 除外の限界（セキュリティ境界ではない・間接的な意味情報・シンボリックリンク・リモート FS・サードパーティ MCP）と **最大 30 分**
- [ ] 公開コード一致: **約 150 文字（65 lexemes）**、一致は **1% 未満**、Org 席のユーザーは個人設定で変更不可
- [ ] 著作権補償: **組織プランのみ・未改変の出力**、[NEW] フィルターは 2026-04-03 以降必須ではない
- [ ] 保持: Business/Enterprise は **IDE は保持なし／その他 28 日**、エンゲージメントデータ **2 年**
- [ ] 学習利用: 組織プランは **使われない**、個人プランは [NEW] **オプトアウトしない限り使われ得る**
- [ ] データフロー: HTTPS → 文脈収集（FIM・隣接タブ）→ **Azure 上のプロキシ** → 有害コンテンツフィルター → LLM → 後処理（品質・脆弱性・公開コード）→ 切り詰め/破棄 → 配信
- [ ] 複数 Org: 多くは **最も緩い**、公開コード一致・メトリクス API は **最も厳しい**／複数 Enterprise は **最も厳しい**
- [ ] 監査ログ: 設定・ライセンス・エージェント活動。**プロンプトは含まれない**。`action:copilot`、**180 日**
- [ ] REST API: `/orgs/{org}/copilot/billing/...`、Org オーナー、`manage_billing:copilot`、取り消しは **請求期間の終わり**
- [ ] CLI は 2 系統。旧拡張: `gh extension install github/gh-copilot`、`gh auth login`、`suggest` / `explain`、`-t shell|git|gh`、メニューは即実行しない、実行は公式 `ghcs`。現行: `npm install -g @github/copilot`、`/login`、`-p`、Shift+Tab でプランモード、**`--deny-tool` が優先**
- [ ] 指示ファイル: `.github/copilot-instructions.md`、`.github/instructions/*.instructions.md`（`applyTo`）、`AGENTS.md`、プロンプトファイルは `.github/prompts/*.prompt.md`（呼び出し時のみ）
- [ ] コードレビュー: head ブランチの指示を読む、モデル変更不可、既定では必須承認にカウントされない
- [ ] Spaces は Free でも作成可、Spark は github.com 版終了 [NEW]
- [ ] 責任ある AI 6 原則（公平性・信頼性と安全性・プライバシーとセキュリティ・包括性・透明性・説明責任）
- [ ] 4S（Single / Specific / Short / Surround）と zero/one/few-shot

### 7.2 高頻出ひっかけ一覧（一行で判定）

| 問われ方 | 判定 |
|---|---|
| Free/Pro でコンテンツ除外 | × |
| コンテンツ除外はセキュリティ境界 | × |
| 除外は即時反映 | ×（最大 30 分） |
| Business の IDE チャットは 28 日保存 | ×（保持しない） |
| Business のデータが学習に使われる | × |
| 個人プランは学習に使われない | ×（[NEW] オプトアウトしない限り使われ得る） |
| 著作権補償は個人プランにもある | × |
| 補償は改変後のコードにも及ぶ | ×（未改変の出力） |
| 公開コードとの一致＝著作権侵害 | × |
| 監査ログでプロンプトが見られる | × |
| 監査ログは無期限保存 | ×（180 日） |
| `--allow-all-tools` が `--deny-tool` に勝つ | × |
| `gh copilot suggest` は即実行する | ×（提案のみ。実行は公式 `ghcs` と確認） |
| `--target git` と `--target gh` は同じ | ×（Git 操作 vs GitHub CLI） |
| Copilot Enterprise は GHES で使える | × |
| プロンプトファイルは自動適用 | × |
| 組織カスタム指示はローカルの IDE チャットに適用される | × |
| Copilot のレビュー承認は常に必須承認を満たす | ×（設定で有効化した場合のみ） |
| 後処理で不合格の応答は自動修正される | ×（切り詰め/破棄） |
| few-shot はモデルを再学習させる | × |

### 7.3 当日の心構え

- 問題文の **プラン名・ロール（誰が）・面（IDE / GitHub.com / CLI）** に下線を引くつもりで読む。答えはこの 3 つで決まることが多い
- CLI の設問はまず旧拡張（`suggest` / `explain` / `ghcs`）か現行の `copilot` かを切り分ける
- 複数選択は約 1/3 を占めるという報告がある。「いくつ選べ」を確認し、公式 Practice Assessment より難しい実務判断（提案の即実行禁止、説明してから実行、最小権限）も想定する
- 新旧仕様が分かれる設問（課金・著作権補償・旧 CLI・Spark）は、**問題文の前提に合う方** を選ぶ
- 直前の練習は別ファイル `gh-300-mock-exam.html`（10 問 × 5 セット）を使う。このガイド本文には問題・解答を置いていません
- 休憩を取る場合はその前に見直しを済ませる（休憩後は戻れない）
- 迷ったら「**人間が検証する**」「**最小権限**」「**組織プランでのみ管理機能**」の原則に沿う選択肢が正解に近い

### 7.4 公式出典（参照日 2026-12-03）

| 資料 | URL |
|---|---|
| Study guide for Exam GH-300（Skills measured as of August 7, 2026） | https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-300 |
| 同 日本語版 | https://learn.microsoft.com/ja-jp/credentials/certifications/resources/study-guides/gh-300 |
| GitHub Copilot 認定ページ（試験時間・言語・有効期間） | https://learn.microsoft.com/en-us/credentials/certifications/github-copilot/ |
| Plans for GitHub Copilot | https://docs.github.com/en/copilot/get-started/plans |
| Content exclusion for GitHub Copilot | https://docs.github.com/en/copilot/concepts/context/content-exclusion |
| Excluding content from GitHub Copilot | https://docs.github.com/en/copilot/how-tos/configure-content-exclusion/exclude-content-from-copilot |
| Feature availability when policies conflict | https://docs.github.com/en/copilot/reference/policy-conflicts |
| Reviewing audit logs for GitHub Copilot | https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-organization/review-activity/review-audit-logs |
| REST API endpoints for Copilot user management | https://docs.github.com/en/rest/copilot/copilot-user-management |
| GitHub Copilot CLI / Installing / Command reference | https://docs.github.com/en/copilot/concepts/agents/copilot-cli/about-copilot-cli |
| GitHub Copilot in the CLI（拡張リポジトリ / README） | https://github.com/github/gh-copilot |
| GitHub Copilot General Availability in the CLI（2024-03-21、`ghcs` / `ghce`） | https://github.blog/changelog/2024-03-21-github-copilot-general-availability-in-the-cli/ |
| GitHub Next: Copilot Completions in the CLI（テクニカルプレビューの `??` / `git?` / `gh?`） | https://githubnext.com/projects/copilot-completions-cli/ |
| Upcoming deprecation of gh-copilot CLI extension（2025-09-25） | https://github.blog/changelog/2025-09-25-upcoming-deprecation-of-gh-copilot-cli-extension/ |
| Boost your CLI skills with GitHub Copilot（`--target` と対話の流れ） | https://github.blog/developer-skills/programming-languages-and-frameworks/boost-your-cli-skills-with-github-copilot/ |
| Content exclusions generally available in Copilot app and CLI（2026-09-02） | https://github.blog/changelog/2026-09-02-content-exclusions-generally-available-in-copilot-app-and-cli/ |
| Learn: GitHub Copilot Across Environments（Command Line を含む学習モジュール） | https://learn.microsoft.com/en-us/training/modules/github-copilot-across-environments/ |
| Custom instructions / Prompt files | https://docs.github.com/en/copilot/concepts/prompting/response-customization |
| GitHub Copilot code review | https://docs.github.com/en/copilot/concepts/agents/code-review |
| About GitHub Copilot Spaces | https://docs.github.com/en/copilot/concepts/spaces |
| Upcoming deprecation of GitHub Spark on github.com（2026-08-04） | https://github.blog/changelog/2026-08-04-upcoming-deprecation-of-github-spark-on-github-com/ |
| Managing Copilot policies as an individual subscriber（学習利用のオプトアウト） | https://docs.github.com/en/copilot/how-tos/manage-your-account/manage-policies |
| Responsible use: Copilot inline suggestions（6 原則・処理パイプライン） | https://docs.github.com/en/copilot/responsible-use/copilot-code-completion |
| GitHub Copilot 製品ページ FAQ・Trust Center（保持期間・重複検出フィルター） | https://github.com/features/copilot ／ https://copilot.github.trust.page/faq |
| Customer Copyright Commitment Required Mitigations（2026-04-03 の変更） | https://learn.microsoft.com/en-us/legal/cognitive-services/openai/customer-copyright-commitment |
| Learn: Introduction to prompt engineering with GitHub Copilot（4S・データフロー） | https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/ |

> [!NOTE] 注意
> GitHub Copilot は更新が速く、公式 Docs と試験問題の版がずれることがあります。このガイドは参照日時点の一次情報に基づきます。公式 PDF や Docs の本文はこのガイドに転載していません。
