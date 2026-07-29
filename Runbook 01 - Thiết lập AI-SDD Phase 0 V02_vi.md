# 01 Phase 0 - Thiết lập AI/SDD V02

## 1. Mục đích của Phase 0

Phase 0 là giai đoạn xây dựng hàng rào an toàn trước khi triển khai.

Trước khi giao việc phát triển demo Thay thế TERASOLUNA.NET cho AI, cần chuẩn bị các điều sau.

- Thông tin được phép đọc và thông tin cấm
- Phương châm cố định .NET 10
- Phương châm quản lý thông tin S2
- Bản chính thức duy nhất của Spec Pack
- Quản lý trạng thái Draft / Reviewed / Approved của sản phẩm bàn giao
- Cấu hình phân quyền Claude Code
- Môi trường thực thi Python/API
- Đầu vào/đầu ra của review độc lập OpenAI API
- Góc nhìn review của con người
- Traceability (khả năng truy vết)
- Secret Scan / kiểm tra cấm đưa vào AI

## 2. Thư mục ban đầu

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

## 3. Template cần copy

Trong V02 sử dụng `RUNBOOK_DIR`.

```bash
cp "$RUNBOOK_DIR/templates/CLAUDE.md" ./CLAUDE.md
mkdir -p .claude
cp "$RUNBOOK_DIR/templates/claude_settings.json" ./.claude/settings.json
cp "$RUNBOOK_DIR/templates/openai_review_schema.json" ./templates/openai_review_schema.json
cp "$RUNBOOK_DIR/templates/gpt_review_schema.json" ./templates/gpt_review_schema.json
cp "$RUNBOOK_DIR/templates/gitignore.template" ./.gitignore
cp "$RUNBOOK_DIR/templates/global.json.template" ./global.json
cp "$RUNBOOK_DIR/templates/requirements.txt" ./requirements.txt
cp "$RUNBOOK_DIR/templates/env.template" ./env.local.template
cp "$RUNBOOK_DIR/checklists/HUMAN_REVIEW_CHECKLIST.md" ./checklists/HUMAN_REVIEW_CHECKLIST.md
cp "$RUNBOOK_DIR/scripts/openai_review_runner_sample.py" ./scripts/openai_review_runner_sample.py
cp "$RUNBOOK_DIR/scripts/claude_api_batch_sample.py" ./scripts/claude_api_batch_sample.py
cp "$RUNBOOK_DIR/scripts/prepare_review_inputs.sh" ./scripts/prepare_review_inputs.sh
cp "$RUNBOOK_DIR/scripts/prepare_review_inputs.ps1" ./scripts/prepare_review_inputs.ps1
```

## 4. Môi trường thực thi Python/API

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp env.local.template env.local
```

File biến môi trường cục bộ dùng để cấu hình tại máy local, và bị cấm commit.

## 5. Xác nhận .NET SDK

```bash
dotnet --info
dotnet --list-sdks
```

`global.json` được dùng để cố định phiên bản chính (major version) của .NET 10 SDK. Phiên bản SDK thực tế có thể cập nhật theo phiên bản khả dụng trong môi trường phát triển.

## 6. Sản phẩm bàn giao của Phase 0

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

## 7. Điều kiện hoàn thành Phase 0

- `CLAUDE.md` và `.claude/settings.json` đã được bố trí
- `.gitignore` có bao gồm thông tin bí mật・giấy phép・file tạm thời
- Python venv đã được tạo
- Cài đặt `requirements.txt` đã thành công
- File biến môi trường cục bộ chỉ tồn tại tại máy local, ngoài đối tượng quản lý Git
- Đã xác nhận kết quả `dotnet --info`
- Đã có phương châm Secret Scan / kiểm tra cấm đưa vào AI
- Đã định nghĩa giới hạn đầu vào trước khi thực thi review OpenAI
- Đã ghi rõ người phán đoán để tiến sang Phase 1
