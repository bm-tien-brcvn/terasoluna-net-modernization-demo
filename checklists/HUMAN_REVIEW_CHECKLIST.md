# Human Review Checklist - TERASOLUNA.NET Replacement Demo V02

## 1. Spec
- [ ] Spec PackのACを満たしている
- [ ] Spec Packにない仕様を勝手に追加していない
- [ ] 商品中計ミニ業務が実F-GDC仕様の再現ではないことが明記されている
- [ ] 不明点がOpen Issuesに分離されている
- [ ] .NET 10 LTS固定方針に反していない

## 2. Architecture
- [ ] ASP.NET Core / Application Service / Repositoryの責務が分離されている
- [ ] EF Core / Dapperの使い分けが説明できる
- [ ] Worker Service、帳票、HULFT風連携がUIから分離されている
- [ ] UI方式がWeb固定の提案になっていない

## 3. Legacy .NET Demo
- [ ] Legacy .NET Demoがコンパイル必須ではない疑似資産であることが明記されている
- [ ] 現行資産を否定する表現になっていない
- [ ] TERASOLUNA.NET依存の棚卸し観点がある
- [ ] VB.NET→C#変換方針がある
- [ ] Form認証、Session、ViewState等の扱いが整理されている

## 4. SQL / DB
- [ ] SQL Server既存前提と矛盾していない
- [ ] SQL 105本の所在分類がある
- [ ] VB.NET直書き、外部SQL、TERASOLUNA.NET設定、ストアド、View、帳票SQL、連携SQL、バッチSQLが考慮されている
- [ ] ORDER BY、NULL、日付、数値、トランザクション、性能の観点がある
- [ ] SQL Server Docker / LocalDB / 共有DBの選択肢がある

## 5. ExcelCreator / HULFT
- [ ] ExcelCreator 2016のDLL/API/テンプレート/ライセンス確認観点がある
- [ ] ExcelCreator 12等の後継候補検証が直接採用前提になっていない
- [ ] 帳票比較で値、セル位置、書式、印刷範囲、改ページが考慮されている
- [ ] HULFT-HUB/HULFT8を単なるファイル出力として扱っていない
- [ ] 送受信、履歴、再送、二重送信防止、責任分界、切替が考慮されている
- [ ] HULFT実管理情報を含めていない

## 6. Security / AI Governance
- [ ] S2情報、秘密情報、本番データが含まれていない
- [ ] .env、secrets、ライセンス、証明書がGit対象外である
- [ ] OpenAIレビュー投入前に機密混入チェックを実施している
- [ ] AI利用ログ、採否理由、レビュー者が記録される

## 7. Test / Comparison
- [ ] 正常系・異常系・境界値がある
- [ ] 権限テストがある
- [ ] 帳票比較がある
- [ ] HULFT風ファイル比較がある
- [ ] ゴールデンマスターがある
- [ ] 現新比較テストがある
- [ ] 差分分類表がある

## 8. Demo Readiness
- [ ] READMEから起動できる
- [ ] デモ台本がある
- [ ] PoC接続説明がある
- [ ] 制約が明記されている
- [ ] 顧客に「実F-GDC仕様の再現」と誤解されない
- [ ] Java/Spring/Oracle移行文脈が不適切に残っていない

## 9. Finalization
- [ ] ZIP再生成手順がある
- [ ] SHA256チェックサムがある
- [ ] 最終ファイル一覧がある
- [ ] 最終Human Reviewが保存されている
