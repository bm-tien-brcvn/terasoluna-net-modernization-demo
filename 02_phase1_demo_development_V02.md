# 02 Phase 1 - TERASOLUNA.NET Replacement Demo Development V02

Phase 1は、F-GDC/商品中計向けTERASOLUNA.NETリプレイスのデモを作るフェーズである。ターゲットは **.NET 10 LTS固定** とする。

各Dayは、必ず以下の順で進める。

```text
Plan → Human Approval → 実行 → テスト/検証 → Claude Self Review → prepare_review_inputs → OpenAI Independent Review → 修正Plan → Human Approval → 修正 → Human Final Review
```

---

## 共通：Day開始プロンプト

```text
<variables>
TICKET_ID: {{TICKET_ID}}
TICKET_TITLE: {{TICKET_TITLE}}
TARGET_SCOPE: {{TARGET_SCOPE}}
CHANGE_TYPE: {{CHANGE_TYPE}}
MODE: Standard
PRIMARY_RISK: {{PRIMARY_RISK}}
</variables>

CLAUDE.md、.claude/settings.json、docs/phase0/*、docs/changes/{{TICKET_ID}}/spec-pack.mdを前提に、今日の作業Planを出してください。
承認前に編集・コマンド実行しないでください。

出力:
1. 今日の目的
2. 読むファイル
3. 更新するファイル
4. 実装/生成手順
5. テスト手順
6. レビュー観点
7. Stop/Ask条件
8. AI投入禁止情報に触れないための確認
```

---

## Day 1 DEMO-001 デモ目的・スコープ確定

作成対象:
- `docs/changes/DEMO-001/spec-pack.md`
- `docs/demo/00_overview.md`
- `docs/demo/scope.md`
- `docs/demo/assumptions-and-constraints.md`

AC:
- デモ目的が1文で説明できる
- Legacy .NET Demo / Modernized .NET 10 Demo / Migration & Comparison Demoの3構成が明記されている
- 商品中計ミニ業務が実F-GDC仕様ではないことが明記されている
- F-GDC基本属性（2010年構築、利用者60名、J-SOX非対象、S2、第2DC、BSHIWAY、開発標準テンプレート未使用、技術輸出管理対象非対象）が明記されている
- .NET 10固定が明記されている
- 本番PoCの代替ではないことが明記されている

## Day 2 DEMO-002 商品中計ミニ業務シナリオ・状態遷移・権限定義

対象:
- `docs/demo/01_demo_scenario.md`
- `docs/demo/state_transition.md`
- `docs/demo/role_matrix.md`
- `docs/demo/screen_list.md`

AC:
- 商品計画登録、承認、差戻し、帳票出力、HULFT風連携、締めバッチの流れがある
- 状態遷移: `DRAFT`, `SUBMITTED`, `APPROVED`, `REJECTED`, `CANCELLED`, `CLOSED`
- ロール: 商品計画担当、承認者、管理者、運用者、監査担当
- 画面一覧にUI方式分岐がある

## Day 3 DEMO-003 DB設計・SQL Server実行環境・ゴールデンマスター

対象:
- `docs/demo/table_design.md`
- `docs/demo/sqlserver_environment.md`
- `migration-and-comparison/golden-master/golden_master_policy.md`
- `migration-and-comparison/table_mapping.md`

AC:
- SQL Server Docker / LocalDB / 共有SQL Server の選択肢がある
- SQL Server 2019互換、照合順序、nvarchar、decimal、date/datetime2、NULL、ORDER BY、トランザクション観点がある
- ゴールデンマスターの対象が画面、DB、帳票、HULFT風ファイル、バッチ、ログに分かれている

## Day 4 DEMO-004 Legacy .NET Demo構造設計

対象:
- `legacy-net-demo/`
- `docs/demo/02_legacy_structure.md`

AC:
- Legacy .NET Demoはコンパイル必須ではない疑似資産であると明記
- 長期運用で自然に生じやすい課題の教材として表現し、現行資産を否定しない
- TERASOLUNA.NET依存、VB.NET、Form認証、ExcelCreator、HULFT、SQL所在分散を整理

## Day 5 DEMO-005 Legacy .NET Demo疑似実装

対象:
- `legacy-net-demo/src/`
- `legacy-net-demo/sql/`
- `legacy-net-demo/docs/`

AC:
- 疑似VB.NETソースがある
- 実TERASOLUNA.NET DLLや顧客実資産を含まない
- `legacy-net-demo/docs/legacy_limitations.md` に非実行前提が明記されている

## Day 6 DEMO-006 Modernized .NET 10ソリューション土台作成

対象:
- `modernized-net10-demo/`
- `global.json`
- `docs/demo/03_modernized_structure.md`

AC:
- `dotnet new` で作るプロジェクト構成案がある
- .NET 10 SDK方針が明記されている
- NuGet候補が `templates/nuget_packages.md` と整合する
- `dotnet build` が実行対象では成功する

## Day 7 DEMO-007 SQL Server接続・EF Core/Dapper基盤

対象:
- `docker/`
- `modernized-net10-demo/src/ProductPlan.Infrastructure/`
- `docs/demo/db_access_policy.md`

AC:
- Docker / LocalDB / 共有DBの選択条件がある
- EF CoreとDapperの使い分けがある
- appsettingsに実秘密情報を入れない
- Dapper SQLはRepository層に閉じている

## Day 8 DEMO-008 主要画面・Application Service・Repository実装

AC:
- 商品計画一覧、登録、詳細、承認/差戻しの代表パスがある
- Controllerは薄く、Application Serviceに業務ロジックを寄せる
- RepositoryはDBアクセスを担当する
- xUnitテストがある

## Day 9 DEMO-009 Form認証移行論点

AC:
- 現行Form認証、Cookie、Session、ViewState風依存、BSHIWAY/TC/GDC連携論点がある
- ASP.NET Core Cookie/OIDC/外部認証への候補が整理されている
- CSRF、SameSite、Cookie Secure/HttpOnlyの観点がある

## Day 10 DEMO-010 入力チェック・例外・ログ・監査ログ

AC:
- FluentValidationまたは同等の入力チェック方針がある
- Serilog構造化ログとtraceId/correlationIdがある
- 監査ログに誰が、いつ、何を、結果、対象、理由を記録する

## Day 11 DEMO-011 SQL資産整理

AC:
- SQL 105本を想定した所在分類がある
- VB.NET直書き、外部SQL、TERASOLUNA.NET/iBATIS.NET系設定、NHibernate、ストアド、View、帳票SQL、連携SQL、バッチSQLに分類
- SQL Injection、ORDER BY、NULL、日付、decimal、性能のレビュー観点がある

## Day 12 DEMO-012 VB.NET→C#変換方針

AC:
- 全面C#化 / 段階C#化 / VB.NET一部継続の比較がある
- 現行162万Step規模に対して一括変換を前提にしない
- AI変換の人間レビュー、テスト、採否ログがある

## Day 13 DEMO-013 ExcelCreator 2016棚卸し・帳票比較

対象:
- `migration-and-comparison/report-comparison/excelcreator_inventory.md`
- `migration-and-comparison/report-comparison/report_template_mapping.md`
- `migration-and-comparison/report-comparison/report_comparison_matrix.md`

AC:
- DLL/API/テンプレート/ライセンス/サーバ実行/Office要否が確認観点にある
- ExcelCreator 12等は後継候補であり直接採用前提ではない
- 値、セル位置、書式、印刷範囲、改ページ、PDF出力を比較する

## Day 14 DEMO-014 HULFT-HUB/HULFT8風連携

AC:
- デモで扱う範囲と本番PoCで扱う範囲が表で分かれている
- 送信、受信、履歴、再送、二重送信防止、HUB経路、責任分界、切替がある
- HULFT実管理情報を含めない

## Day 15 DEMO-015 Worker Service・締めバッチ・ジョブ履歴

AC:
- Worker Serviceまたはコンソールで締めバッチを疑似実装
- 冪等性、再実行、途中失敗、ジョブ履歴、ロックを扱う

## Day 16 DEMO-016 現行資産マッピング・トレーサビリティ

AC:
- 画面、VB.NET、TERASOLUNA.NET依存、SQL、帳票、HULFT、バッチ、テストの対応表がある
- 要件→設計→コード→テスト→レビューが追える

## Day 17 DEMO-017 現新比較・差分分類

AC:
- ゴールデンマスター比較がある
- 差分分類: 不具合、仕様差、許容差、要確認、現行バグ、データ差、環境差
- 帳票・HULFT風ファイル・DB・画面・バッチの比較観点がある

## Day 18 DEMO-018 OpenAIレビュー・Claude修正・Human Review運用

AC:
- `prepare_review_inputs` が実行できる
- OpenAIレビューJSONが保存される
- 人間の採否判断が `human-review.md` に残る

## Day 19 DEMO-019 デモ台本・PoC接続

AC:
- 顧客向けに、実F-GDC仕様再現ではないと明示
- 本格PoCで実資産を使って確認する論点が明確
- 5〜10分版、30分版、社内技術版の台本がある

## Day 20 DEMO-020 最終レビュー・ZIP再生成・チェックサム

AC:
- `validate_runbook_package.py` または同等の検証が通る
- Java/Spring/Oracle移行文脈が不適切に残っていない
- ZIPとSHA256が作成されている
- 成果物一覧と最終判定がある
