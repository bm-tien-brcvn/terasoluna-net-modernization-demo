# 01 Phase 0 - AI/SDD Setup V02

## 1. Phase 0の目的

Phase 0は、実装前の安全柵を作るフェーズである。

AIにTERASOLUNA.NETリプレイスのデモ開発を任せる前に、以下を整える。

- 読ませてよい情報と禁止情報
- .NET 10固定方針
- S2情報管理方針
- Spec Packの単一正
- 成果物のDraft / Reviewed / Approved管理
- Claude Code権限設定
- Python/API実行環境
- OpenAI API独立レビューの入出力
- 人間レビュー観点
- Traceability
- Secret Scan / AI投入禁止チェック

## 2. 初期ディレクトリ

```bash
mkdir -p .claude/rules \
  docs/phase0 \
  docs/architecture \
  docs/standards \
  docs/changes/DEMO-000 \
  docs/demo \
  legacy-net-demo \
  modernized-net10-demo \
  migration-and-comparison \
  docker \
  scripts \
  checklists \
  templates \
  tmp
```

## 3. コピーするテンプレート

V02では `RUNBOOK_DIR` を使う。

```bash
cp "$RUNBOOK_DIR/templates/CLAUDE.md" ./CLAUDE.md
mkdir -p .claude
cp "$RUNBOOK_DIR/templates/claude_settings.json" ./.claude/settings.json
cp "$RUNBOOK_DIR/templates/openai_review_schema.json" ./templates/openai_review_schema.json
cp "$RUNBOOK_DIR/templates/gpt_review_schema.json" ./templates/gpt_review_schema.json
cp "$RUNBOOK_DIR/templates/gitignore.template" ./.gitignore
cp "$RUNBOOK_DIR/templates/global.json.template" ./global.json
cp "$RUNBOOK_DIR/templates/requirements.txt" ./requirements.txt
cp "$RUNBOOK_DIR/templates/env.template" ./.env.template
cp "$RUNBOOK_DIR/checklists/HUMAN_REVIEW_CHECKLIST.md" ./checklists/HUMAN_REVIEW_CHECKLIST.md
cp "$RUNBOOK_DIR/scripts/openai_review_runner_sample.py" ./scripts/openai_review_runner_sample.py
cp "$RUNBOOK_DIR/scripts/claude_api_batch_sample.py" ./scripts/claude_api_batch_sample.py
cp "$RUNBOOK_DIR/scripts/prepare_review_inputs.sh" ./scripts/prepare_review_inputs.sh
cp "$RUNBOOK_DIR/scripts/prepare_review_inputs.ps1" ./scripts/prepare_review_inputs.ps1
```

## 4. Python/API実行環境

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.template .env
```

`.env` はローカル設定用であり、コミット禁止である。

## 5. .NET SDK確認

```bash
dotnet --info
dotnet --list-sdks
```

`global.json` は .NET 10 SDKのメジャーバージョンを固定するために使う。実際のSDKバージョンは開発環境で利用可能なものへ更新してよい。

## 6. Phase 0成果物

- `docs/changes/DEMO-000/spec-pack.md`
- `docs/changes/DEMO-000/open-issues.md`
- `docs/changes/DEMO-000/phase-status.md`
- `docs/phase0/ai-sdd-operation-rule.md`
- `docs/phase0/context-loading-policy.md`
- `docs/phase0/security-gate.md`
- `docs/phase0/artifact-governance.md`
- `docs/phase0/openai-review-operation.md`
- `docs/phase0/traceability-matrix.md`
- `docs/phase0/development-environment.md`
- `docs/phase0/quality-gate.md`

## 7. Phase 0完了条件

- `CLAUDE.md` と `.claude/settings.json` が配置済み
- `.gitignore` に秘密情報・ライセンス・一時ファイルが含まれている
- Python venvが作成済み
- `requirements.txt` のインストールが成功済み
- `.env` はローカルのみで、Git管理対象外
- `dotnet --info` の結果を確認済み
- Secret Scan / AI投入禁止チェックの方針がある
- OpenAIレビュー実行前の投入制限が定義済み
- Phase 1に進む判断者が明記されている
