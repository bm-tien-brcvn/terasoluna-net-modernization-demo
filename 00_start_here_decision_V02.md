# 00 Start Here - BSW TERASOLUNA.NET AI/SDD Runbook V02

## 1. このRunbookの対象

本Runbookは、F-GDC/商品中計のTERASOLUNA.NET資産を、**.NET 10 LTS / ASP.NET Core / C# / SQL Server / EF Core＋Dapper** へ段階的にモダナイズするデモ開発のためのAI/SDD実施手順である。

本Runbookは、Java / Spring MVC / Oracle移行のRunbookではない。

## 2. 固定前提

- F-GDC/商品中計はTERASOLUNA.NETを使用している。
- 現行主要言語はVB.NET。
- 現行DBはSQL Server 2019。
- 現行帳票はExcelCreator 2016。
- 現行連携はHULFT-HUB / HULFT8。
- 現行認証はForm認証。
- 本デモのターゲットは **.NET 10 LTS固定**。
- Legacy .NET Demoは、原則としてコンパイル必須ではない疑似現行資産である。
- 本デモはF-GDC実仕様の完全再現ではなく、移行論点を説明する疑似デモである。

## 3. 正しい実行順

```text
1. V02 ZIPを展開する
2. RUNBOOK_DIRを設定する
3. 新規リポジトリを作る
4. templates/CLAUDE.md をリポジトリ直下にコピーする
5. templates/claude_settings.json を .claude/settings.json にコピーする
6. templates/gitignore.template を .gitignore にコピーする
7. templates/global.json.template を global.json にコピーする
8. requirements.txt / .env.template / scripts をコピーする
9. Python venvを作る
10. VS Codeで開く
11. Claude Codeで prompts/00_COMMON_CLAUDE_CODE_START.md を貼る
12. prompts/01_PHASE0_PROMPTS.md を順に実行する
13. Phase 0を人間レビューし、Approvedにする
14. prompts/02_PHASE1_PROMPTS.md のDay 1から順に進める
15. 各DayでPlan → 承認 → 実行 → Self Review → prepare_review_inputs → OpenAI Review → 修正 → Human Reviewを行う
```

## 4. 最初に実行するコマンド例

```bash
unzip BSW_TERASOLUNA_NET_AI_SDD_Runbook_V02.zip -d ./runbook-tools
export RUNBOOK_DIR="$(pwd)/runbook-tools/BSW_TERASOLUNA_NET_AI_SDD_Runbook_V02"

mkdir terasoluna-net-modernization-demo
cd terasoluna-net-modernization-demo
git init
mkdir -p .claude docs/changes/DEMO-000 docs/phase0 docs/demo legacy-net-demo modernized-net10-demo migration-and-comparison docker scripts checklists templates tmp

cp "$RUNBOOK_DIR/templates/CLAUDE.md" ./CLAUDE.md
cp "$RUNBOOK_DIR/templates/claude_settings.json" ./.claude/settings.json
cp "$RUNBOOK_DIR/templates/gitignore.template" ./.gitignore
cp "$RUNBOOK_DIR/templates/global.json.template" ./global.json
cp "$RUNBOOK_DIR/templates/requirements.txt" ./requirements.txt
cp "$RUNBOOK_DIR/templates/env.template" ./.env.template
cp "$RUNBOOK_DIR/templates/openai_review_schema.json" ./templates/openai_review_schema.json
cp "$RUNBOOK_DIR/templates/gpt_review_schema.json" ./templates/gpt_review_schema.json
cp "$RUNBOOK_DIR/checklists/HUMAN_REVIEW_CHECKLIST.md" ./checklists/HUMAN_REVIEW_CHECKLIST.md
cp "$RUNBOOK_DIR/scripts/"*.py ./scripts/
cp "$RUNBOOK_DIR/scripts/prepare_review_inputs.sh" ./scripts/
cp "$RUNBOOK_DIR/scripts/prepare_review_inputs.ps1" ./scripts/

python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 5. 次に読むファイル

1. `01_phase0_ai_sdd_setup_V02.md`
2. `02_phase1_demo_development_V02.md`
3. `prompts/00_COMMON_CLAUDE_CODE_START.md`
4. `checklists/HUMAN_REVIEW_CHECKLIST.md`
