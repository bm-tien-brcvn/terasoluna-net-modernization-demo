# 00 Bắt đầu tại đây - Runbook AI/SDD BSW TERASOLUNA.NET V02

## 1. Đối tượng của Runbook này

Runbook này là quy trình thực hiện AI/SDD dành cho việc phát triển demo hiện đại hóa theo giai đoạn tài sản TERASOLUNA.NET của F-GDC/Kế hoạch trung hạn sản phẩm sang **.NET 10 LTS / ASP.NET Core / C# / SQL Server / EF Core + Dapper**.

Runbook này không phải là Runbook di trú Java / Spring MVC / Oracle.

## 2. Tiền đề cố định

- F-GDC/Kế hoạch trung hạn sản phẩm đang sử dụng TERASOLUNA.NET.
- Ngôn ngữ chính hiện hành là VB.NET.
- DB hiện hành là SQL Server 2019.
- Biểu mẫu hiện hành là ExcelCreator 2016.
- Liên kết hiện hành là HULFT-HUB / HULFT8.
- Xác thực hiện hành là xác thực Form.
- Đích của demo này là **cố định .NET 10 LTS**.
- Legacy .NET Demo về nguyên tắc là tài sản hiện hành giả lập, không bắt buộc phải compile.
- Demo này không phải tái hiện hoàn toàn đặc tả thực tế F-GDC, mà là demo giả lập giải thích luận điểm di trú.

## 3. Thứ tự thực hiện đúng

```text
1. Giải nén ZIP V02
2. Thiết lập RUNBOOK_DIR
3. Tạo repository mới
4. Copy templates/CLAUDE.md vào thư mục gốc repository
5. Copy templates/claude_settings.json vào .claude/settings.json
6. Copy templates/gitignore.template vào .gitignore
7. Copy templates/global.json.template vào global.json
8. Copy requirements.txt / file mẫu biến môi trường / scripts
9. Tạo Python venv
10. Mở bằng VS Code
11. Dán prompts/00_COMMON_CLAUDE_CODE_START.md vào Claude Code
12. Thực thi lần lượt prompts/01_PHASE0_PROMPTS.md
13. Review Phase 0 bằng con người, chuyển sang trạng thái Approved
14. Tiến hành lần lượt từ Day 1 của prompts/02_PHASE1_PROMPTS.md
15. Ở mỗi Day thực hiện Plan → Phê duyệt → Thực thi → Self Review → prepare_review_inputs → OpenAI Review → Sửa đổi → Human Review
```

## 4. Ví dụ lệnh thực thi đầu tiên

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
cp "$RUNBOOK_DIR/templates/env.template" ./env.local.template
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

## 5. File cần đọc tiếp theo

1. `01_phase0_ai_sdd_setup_V02.md`
2. `02_phase1_demo_development_V02.md`
3. `prompts/00_COMMON_CLAUDE_CODE_START.md`
4. `checklists/HUMAN_REVIEW_CHECKLIST.md`
