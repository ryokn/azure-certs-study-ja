# DP-750: Unity Catalog オブジェクトのセキュリティ保護とガバナンス

> **対象資格**: Microsoft Certified: Azure Databricks Data Engineer Associate（試験 DP-750）
> **レベル**: 中級
> **試験ウェイト**: 15〜20%（スキル領域 2/4）
> **元ラーニングパス**: [Secure and govern Unity Catalog objects in Azure Databricks](https://learn.microsoft.com/en-us/training/paths/azure-databricks-data-engineer-secure-govern-unity-catalog/)
> **試験の出題範囲**: [DP-750 スタディガイド](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-750)（Skills measured as of March 11, 2026／ページ最終更新 2026-10-28／参照日 2026-12-04）

---

## ラーニングパスの概要

Unity Catalog による**アクセス制御**（権限、行・列レベル制御、資格情報管理）と**ガバナンス**（説明、ABAC、リネージ、監査、Delta Sharing）を扱う。認証まわり（Key Vault、サービスプリンシパル、マネージド ID）は Azure 側の知識（Microsoft Entra ID）と組み合わせて問われるため、「どの ID をどの場面で使うか」の判断が重要。

### 前提条件
- Azure Databricks ワークスペースと Unity Catalog の理解
- SQL とデータアクセスパターンの知識
- Microsoft Entra ID と Azure セキュリティの基礎

---

## モジュール構成

| # | モジュール名 | 概要 |
|---|---|---|
| 1 | Secure Unity Catalog objects | 権限付与、行・列レベル制御、Key Vault、サービスプリンシパル、マネージド ID |
| 2 | Govern Unity Catalog objects | 説明・メタデータ、ABAC、行フィルター／列マスク、保持、リネージ、監査、Delta Sharing |

---

## モジュール 1: Secure Unity Catalog objects

### 学習目標
- プリンシパルにセキュリティ保護可能オブジェクトへの権限を付与できる
- テーブル／列レベルのアクセス制御と行レベルセキュリティを実装できる
- Key Vault のシークレットを使い、サービスプリンシパルとマネージド ID で認証できる

### 1-1. 権限モデル

Unity Catalog は ANSI SQL の DCL（`GRANT` / `REVOKE`）に準拠する。

- **プリンシパル**: ユーザー、**サービスプリンシパル**（プログラム用 ID）、**グループ**
- **セキュリティ保護可能オブジェクト**: メタストア、カタログ、スキーマ、テーブル、ビュー、ボリューム、関数、外部ロケーション、ストレージ資格情報 など
- **既定は拒否**（明示的に付与しない限りアクセス不可）

```sql
GRANT USE CATALOG ON CATALOG corpdata TO `analysts`;
GRANT USE SCHEMA  ON SCHEMA  corpdata.sales TO `analysts`;
GRANT SELECT      ON TABLE   corpdata.sales.orders TO `analysts`;
```

**テーブルを読むのに最低限必要な権限**

| 階層 | 必要な権限 |
|---|---|
| カタログ | `USE CATALOG` |
| スキーマ | `USE SCHEMA` |
| テーブル | `SELECT` |

- **継承**: 上位（カタログ／スキーマ）で付与した権限は、**将来作成されるオブジェクトも含めて**配下に継承される。
- 運用の基本は **個人ではなくグループに付与**し、最小権限の原則に従う。
- 付与は SQL のほか、**Catalog Explorer** の UI からも可能。

> **試験のポイント**: 「`SELECT` だけでは読めない」。`USE CATALOG` と `USE SCHEMA` が揃って初めてクエリできる。

**判断で迷いやすい権限**

| 権限 | できること・注意点 |
|---|---|
| `MODIFY` | 行の挿入・更新・削除。あわせて `SELECT`・`USE SCHEMA`・`USE CATALOG` も必要 |
| `BROWSE` | データへのアクセスなしで、オブジェクトの存在・名前・説明・タグなどのメタデータを閲覧（データ発見向け） |
| `MANAGE` | 所有者でなくても権限管理・所有権移譲・削除ができる。ただしデータ権限は自動では付かない（自分に明示的に付与できる） |
| `ALL PRIVILEGES` | 対象と配下に適用可能な権限をまとめて暗黙付与。`EXTERNAL USE SCHEMA` は含まれない |
| `READ VOLUME` / `WRITE VOLUME` | ボリューム内ファイルの読み書き |
| `READ FILES`（外部ロケーション） | クラウドストレージの直接読み取り。公式にはボリュームでの管理が推奨 |

### 1-2. テーブル／列レベルのアクセス制御と行レベルセキュリティ

アクセス制御は4つの考え方が組み合わさる（権限、ビュー、行フィルター／列マスク、ABAC）。

| 手法 | 仕組み | 使いどころ |
|---|---|---|
| **テーブル／スキーマ権限** | `GRANT` で粒度を制御 | 基本の制御 |
| **ビュー（動的ビュー）** | 公開する列・行をビューで絞り、ビューにだけ権限を付与 | 列の公開範囲を限定したい |
| **行フィルター** | 関数でユーザー／グループごとに見える行を制限 | 行レベルセキュリティ |
| **列マスク** | 関数で列値をマスク（例: メール、カード番号） | 機微情報の秘匿 |

```sql
-- 行フィルター関数とテーブルへの適用
CREATE FUNCTION sales.region_filter(region STRING)
RETURN IS_ACCOUNT_GROUP_MEMBER('admins') OR region = 'APAC';

ALTER TABLE sales.orders SET ROW FILTER sales.region_filter ON (region);

-- 列マスク関数と適用
CREATE FUNCTION sales.mask_email(email STRING)
RETURN CASE WHEN IS_ACCOUNT_GROUP_MEMBER('pii_readers') THEN email ELSE '***' END;

ALTER TABLE sales.customers ALTER COLUMN email SET MASK sales.mask_email;
```

### 1-3. Azure Key Vault のシークレットへのアクセス

資格情報やパスワードを**ノートブックに直書きしない**。

- Azure Key Vault を**バックエンドとするシークレットスコープ**を作成し、Key Vault のシークレットを Databricks から参照する
- コード内では `dbutils.secrets.get(scope="kv-scope", key="db-password")` で取得する。ノートブック出力は秘匿表示（`[REDACTED]`）されるが、**完全には防げない**。REST API や CLI で返る値は秘匿されない
- Key Vault バックエンドのスコープは **Key Vault に対する読み取り専用のインターフェイス**。シークレットの追加・更新は Azure 側で行う
- 公式ドキュメントでは、Key Vault バックエンドのスコープは **Vault アクセスポリシー**の権限モデルのみ対応（Azure RBAC の Key Vault は切り替えが必要）
- 権限（ACL）は**スコープ単位**で、シークレット個別には設定できない。読める人はスコープ内の全シークレットを読めるため、用途・アプリ単位でスコープを分ける
- 別の選択肢として **Unity Catalog のシークレット**（`catalog.schema.secret` のセキュリティ保護可能オブジェクト。メタストアに接続する全ワークスペースで利用でき、シークレット単位で権限付与）がある。Key Vault バックエンド版は参照日時点でベータ

```bash
# Databricks CLI: スコープの一覧と、権限（ACL）の付与
databricks secrets list-scopes
databricks secrets put-acl kv-scope data-engineers READ
```

### 1-4. サービスプリンシパルによるデータアクセスの認証

- **サービスプリンシパル**: 人ではなく自動化（ジョブ、CI/CD、アプリ）のための ID。Microsoft Entra ID で作成し、Databricks に追加できる。
- 本番ジョブは**個人のユーザーではなくサービスプリンシパルで実行**する（担当者の退職・権限変更の影響を受けない）。
- 認証は OAuth（クライアント ID + シークレット）。シークレットは **Key Vault に保管**する。
- UC 上の権限は、サービスプリンシパルに `GRANT` する。

### 1-5. マネージド ID によるリソースアクセスの認証

- **マネージド ID**: Azure が資格情報を管理する ID。**シークレットのローテーション不要**。
- Azure Databricks では **Azure Databricks 用アクセスコネクタ**（マネージド ID を持つリソース）を使い、**ストレージ資格情報**を作成する。
- 手順の流れ: アクセスコネクタ作成 → ストレージアカウントに **Storage Blob Data Contributor** 等のロールを付与 → UC でストレージ資格情報 → 外部ロケーション作成。
- ストレージ以外のクラウドサービスをコードから呼び出す場合は、UC の**サービス資格情報**（service credential）を使う。ストレージ資格情報（データの保存先）と役割を区別する。

<!-- fig:identity -->

#### サービスプリンシパル vs マネージド ID

| 観点 | サービスプリンシパル | マネージド ID |
|---|---|---|
| 資格情報 | クライアントシークレット／証明書（自分で管理・更新） | **Azure が管理**（シークレットなし） |
| 主な用途 | ジョブ・CI/CD・外部アプリの実行 ID | **ストレージ等の Azure リソースへの接続**（外部ロケーション） |
| 運用負荷 | ローテーションが必要 | 低い |
| 迷ったら | 自動化の「実行主体」 | Azure リソースへの「接続手段」 |

---

## モジュール 2: Govern Unity Catalog objects

### 学習目標
- テーブル・列の定義と説明を整備してデータ発見性を高められる
- ABAC、行フィルター／列マスク、保持ポリシーを構成できる
- リネージ追跡、監査ログ、Delta Sharing を設計・実装できる

### 2-1. 定義と説明によるデータ発見性

```sql
COMMENT ON TABLE sales.orders IS '受注明細。1行=1注文明細';
ALTER TABLE sales.orders ALTER COLUMN amount COMMENT '税抜金額（円）';
```

- テーブル／列のコメントは検索性を高め、**AI/BI Genie** の回答品質にも効く
- **タグ**で分類（機微度、ドメイン、所有者など）を付与できる
- Catalog Explorer では AI 生成コメントの提案も利用できる

### 2-2. 属性ベースアクセス制御（ABAC）

- **管理タグ（governed tags）**とポリシーを組み合わせ、**タグに基づいて**アクセス制御を適用する
- オブジェクトごとに個別設定せず、**タグを付けるだけでポリシーが適用される**ためスケールしやすい。多数のテーブルへ一貫して適用する場合の推奨方式
- 行フィルター／列マスクのポリシーは**カタログ・スキーマ・テーブル**に付与する（メタストアレベルはベータ）
- ポリシーの作成には、付与先の `MANAGE`（または所有権）と、利用する UDF の `EXECUTE` が必要。コンピュートは **Databricks Runtime 16.4 以上またはサーバーレス**

```sql
CREATE POLICY mask_pii
ON SCHEMA prod.sales
COLUMN MASK prod.governance.mask_string
TO `account users` EXCEPT `pii_readers`
FOR TABLES
MATCH COLUMNS has_tag_value('pii', 'email') AS email_col
ON COLUMN email_col;
```

| 方式 | 設定単位 | 管理者 | 向いている場面 |
|---|---|---|---|
| テーブル単位の行フィルター／列マスク | テーブル・列ごと（`ALTER TABLE`） | テーブル所有者（または `MANAGE` + `SELECT`） | テーブル固有のロジック |
| **ABAC ポリシー** | カタログ／スキーマ／テーブル + タグ条件 | 付与先の所有者や `MANAGE` 保持者 | 多数のテーブルに一貫して適用。下位のテーブル所有者は外せない |
| 動的ビュー | ビューの定義 | ビュー所有者 | 元テーブルを見せず、加工・結合した結果だけを公開 |

<!-- fig:access -->

### 2-3. 行フィルターと列マスク（再確認）

- 実体は **SQL ユーザー定義関数**。`ALTER TABLE ... SET ROW FILTER` / `ALTER COLUMN ... SET MASK` で適用
- 呼び出したユーザーの所属グループ（`IS_ACCOUNT_GROUP_MEMBER`）で結果を切り替える

### 2-4. データ保持ポリシー

| プロパティ | 対象 | 既定 |
|---|---|---|
| `delta.logRetentionDuration` | テーブル履歴（トランザクションログ） | 30 日 |
| `delta.deletedFileRetentionDuration` | 参照されなくなったデータファイル（`VACUUM` の削除基準） | 7 日 |

```sql
ALTER TABLE sales.orders SET TBLPROPERTIES (
  'delta.logRetentionDuration' = 'interval 90 days',
  'delta.deletedFileRetentionDuration' = 'interval 90 days');
```

- 過去 90 日のタイムトラベルが必要なら、**両方**を 90 日以上にする（ログだけ延ばしてもデータファイルが消えると読めない）
- Databricks Runtime 18.0 以上（UC マネージドテーブルは 12.2 LTS 以上）では、`deletedFileRetentionDuration` より古い版へのタイムトラベルはブロックされる
- 削除ベクトルなどによる論理削除をファイルからも消すには、`REORG TABLE ... APPLY (PURGE)` の後に、保持期間を過ぎてから `VACUUM` する
- テーブル履歴は長期バックアップの代わりにしない。法令・社内規程の保持期間とストレージコストのバランスで設計する

### 2-5. データリネージ

- UC は**テーブル・列レベルのリネージ**を自動で収集する
- **Catalog Explorer** のリネージタブで、**上流（ソース）・下流（利用先）**、ノートブック／ジョブ／ダッシュボードなどの依存関係を確認
- 併せて、所有者（owner）、履歴（history）、依存関係（dependencies）も確認できる
- 用途: **影響分析**（列を変更したら何が壊れるか）、データ品質問題の**原因追跡**
- システムテーブル `system.access.table_lineage` / `column_lineage` でも照会できる（既定で直近 395 日分を保持）
- 制限: **名前を変更した**カタログ・スキーマ・テーブル・ビュー・列のリネージは引き継がれない。Unity Catalog に登録されていないテーブルは追跡されない

### 2-6. 監査ログ

| 出口 | 内容 | 向いている用途 |
|---|---|---|
| システムテーブル `system.access.audit` | アカウント内の監査イベントを SQL で照会（参照日時点でパブリックプレビュー） | Databricks 内での分析。公式の推奨 |
| Azure の**診断設定** | Log Analytics／ストレージアカウント／Event Hubs へ送信（Premium プラン） | Azure Monitor での横断監視、SIEM 連携、外部保管 |

```sql
SELECT event_time, user_identity.email, action_name, request_params
FROM system.access.audit
WHERE service_name = 'unityCatalog'
  AND event_date >= current_date() - INTERVAL 7 DAYS;
```

- 「誰が・いつ・どのデータにアクセスしたか」を追跡し、コンプライアンス要件に対応する
- 監査ログは機微な情報を含むため、閲覧権限と外部への持ち出しを管理する

### 2-7. Delta Sharing の安全な戦略

**Delta Sharing** は、データをコピーせずに組織外・組織内の相手とライブデータを共有するオープンプロトコル。

> [!NOTE] 名称
> 参照日時点の Azure Databricks ドキュメントでは **OpenSharing** という名称が使われている。試験ガイドの表記は Delta Sharing。

| 用語 | 意味 |
|---|---|
| **共有（Share）** | 共有するテーブル等の集合 |
| **受信者（Recipient）** | 共有を受け取る相手 |
| **プロバイダー** | 共有元 |

| 共有方式 | 受信者 | 備考 |
|---|---|---|
| **Databricks 間** | UC 対応の Databricks ワークスペース | 資格情報の受け渡し不要、制御しやすい |
| **オープン共有** | 任意のクライアント（Spark、Power BI、pandas 等） | ベアラートークン（資格情報ファイル）または **OIDC フェデレーション**で認証。共有データは読み取り専用 |

- 受信者の作成には、メタストア管理者または `CREATE RECIPIENT` 権限が必要
- ベアラートークンの有効期間は**作成から最長 1 年**。2026-02-25 より前に発行された長期・無期限トークンは 2027-02-25 に失効するため、ローテーションを計画する

```sql
CREATE SHARE sales_share;
ALTER SHARE sales_share ADD TABLE prod_share.sales.orders;
CREATE RECIPIENT partner_a;                       -- オープン共有（トークン）
GRANT SELECT ON SHARE sales_share TO RECIPIENT partner_a;
```

**安全な設計の要点**
- **共有対象を最小限**に（必要なテーブル・パーティションのみ）
- 受信者ごとに共有を分け、**最小権限**で付与
- オープン共有では**トークンの有効期限**、IP アクセスリスト等で保護
- 共有利用状況を**監査ログで継続的に確認**
- 外部共有用の**専用カタログ**を設けて境界を明確にする（領域 1 の命名・分離と連動）

---

## まとめ: このスキル領域の重要ポイント

### 要件と手段の対応

| 要件 | 手段 |
|---|---|
| チームにテーブルを読ませる | グループへ `USE CATALOG` + `USE SCHEMA` + `SELECT` |
| 地域ごとに見える行を変える | 行フィルター |
| メール等の値を一部ユーザーに隠す | 列マスク |
| 多数テーブルへ一貫した制御 | タグ + ABAC |
| パスワード・キーを安全に扱う | Key Vault バックエンドのシークレットスコープ |
| 本番ジョブの実行 ID | サービスプリンシパル |
| ストレージへのシークレットレス接続 | マネージド ID（アクセスコネクタ + ストレージ資格情報） |
| 影響分析・原因追跡 | リネージ（Catalog Explorer） |
| 誰がアクセスしたかの証跡 | 監査ログ（システムテーブル／Log Analytics） |
| 外部へのデータ提供 | Delta Sharing（最小共有・トークン管理） |

### 試験での重要ポイント
- 読み取りに必要な権限セット（`USE CATALOG` + `USE SCHEMA` + `SELECT`）
- 権限は**継承**され、グループへの付与が推奨
- サービスプリンシパル（自動化の実行主体）と、マネージド ID（Azure リソース接続）の使い分け
- 行フィルター／列マスクは関数ベース、ABAC はタグ + ポリシーで大規模適用
- ABAC・リネージ・監査ログ・Delta Sharing は試験ガイドの Govern 区分に明記されている

---

## 参考リソース

- [DP-750 スタディガイド](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-750)
- [ラーニングパス: Secure and govern Unity Catalog objects](https://learn.microsoft.com/en-us/training/paths/azure-databricks-data-engineer-secure-govern-unity-catalog/)
- [モジュール: Secure Unity Catalog objects](https://learn.microsoft.com/en-us/training/modules/secure-unity-catalog-objects/)
- [モジュール: Govern Unity Catalog objects](https://learn.microsoft.com/en-us/training/modules/govern-unity-catalog-objects/)
- [Azure Databricks ドキュメント](https://learn.microsoft.com/en-us/azure/databricks/) / [Microsoft Entra ドキュメント](https://learn.microsoft.com/en-us/entra/)

> **作成上の注記**: 構成・学習目標はラーニングパス、出題範囲は試験ガイドに基づく。権限、シークレット、ABAC、保持、監査、共有の仕様は 2026-12-04 に公式ドキュメントと照合した。ベータ機能や名称は変わりやすいため、実装時は最新の公式ドキュメントで確認すること。
