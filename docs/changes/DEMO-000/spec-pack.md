# Spec Pack - DEMO-000: Thiết lập AI-SDD Phase 0

## 1. Ticket

- **Ticket ID**: DEMO-000
- **Tiêu đề**: Thiết lập nền tảng AI-SDD (Phase 0) cho demo hiện đại hóa TERASOLUNA.NET
- **Loại thay đổi**: Thiết lập quy trình / hàng rào an toàn (không phải code nghiệp vụ)
- **Rủi ro chính**: Rò rỉ thông tin S2/bí mật/dữ liệu production ra ngoài (đặc biệt khi gửi review OpenAI); AI tự ý thêm đặc tả ngoài phạm vi cho phép ở các Day tiếp theo.

## 2. Fixed Context (tham chiếu CLAUDE.md mục 2)

- Target system: F-GDC/商品中計
- TERASOLUNA.NET利用: xác nhận là tiền đề cố định
- Hiện hành: VB.NET / .NET Framework / SQL Server 2019 / ExcelCreator 2016 / HULFT-HUB・HULFT8 / xác thực Form
- Đích di trú cố định: .NET 10 LTS / ASP.NET Core / C# / EF Core + Dapper / Serilog / FluentValidation / xUnit
- Legacy .NET Demo là tài sản giả lập, không bắt buộc phải compile
- Demo này **không** tái hiện đặc tả thực tế F-GDC — chỉ minh họa luận điểm di trú bằng nghiệp vụ giả lập

## 3. Phạm vi (Scope) của DEMO-000

DEMO-000 chỉ dựng "hàng rào an toàn" và quy tắc vận hành trước khi bất kỳ Day nào của Phase 1 (DEMO-001 trở đi) được phép bắt đầu. Phạm vi gồm 3 nhóm file rõ ràng, không gộp chung thành một con số duy nhất:

### Nhóm 1 — Sản phẩm bàn giao (đúng 11 file), theo mục 6 "Sản phẩm bàn giao của Phase 0" của Runbook 01 gốc — đây là các tài liệu do prompt P0-001 yêu cầu soạn thảo:

1. `docs/changes/DEMO-000/spec-pack.md` (chính file này)
2. `docs/changes/DEMO-000/open-issues.md`
3. `docs/changes/DEMO-000/phase-status.md`
4. `docs/phase0/ai-sdd-operation-rule.md`
5. `docs/phase0/context-loading-policy.md`
6. `docs/phase0/security-gate.md`
7. `docs/phase0/artifact-governance.md`
8. `docs/phase0/openai-review-operation.md`
9. `docs/phase0/traceability-matrix.md`
10. `docs/phase0/development-environment.md`
11. `docs/phase0/quality-gate.md`

### Nhóm 2 — Hạ tầng/template đã copy sẵn, theo mục 2-3 "Thư mục ban đầu"/"Template cần copy" của Runbook 01 gốc — không phải "sản phẩm bàn giao" nhưng vẫn thuộc phạm vi Phase 0 vì chính Runbook 01 yêu cầu các bước setup này:

`CLAUDE.md`, `.claude/settings.json`, `.gitignore`, `global.json`, `requirements.txt`, `env.local.template`, `checklists/HUMAN_REVIEW_CHECKLIST.md`, `scripts/openai_review_runner_sample.py`, `scripts/claude_api_batch_sample.py`, `scripts/prepare_review_inputs.ps1`, `scripts/prepare_review_inputs.sh`, `scripts/validate_runbook_package.py`, `templates/openai_review_schema.json`, `templates/gpt_review_schema.json`.

### Nhóm 3 — Tài liệu tham khảo bổ sung — không nằm trong yêu cầu chính thức nào của Runbook 01, nhưng được giữ lại trong repo vì đang được sử dụng thực tế trong quy trình (ví dụ `prompts/03_OPENAI_API_REVIEW_PROMPTS_vi.md` được `scripts/openai_review_runner_sample.py` đọc trực tiếp):

`prompts/*.md` (cả bản tiếng Nhật và tiếng Việt), và bản copy tài liệu Runbook gốc ở root (`00_start_here_decision_V02.md`, `01_phase0_ai_sdd_setup_V02.md`, `02_phase1_demo_development_V02.md`, `Runbook 00/01/02 - ...vi.md`). Nhóm này **không tính vào AC "sản phẩm bàn giao"** của Nhóm 1, chỉ ghi nhận sự tồn tại để tránh hiểu nhầm là phạm vi bị vượt quá.

Ngoài phạm vi (out of scope): mọi nội dung nghiệp vụ, code, thiết kế DB, so sánh bảng biểu, HULFT thực tế — các nội dung này thuộc Phase 1 (Day 1 trở đi, xem `prompts/02_PHASE1_PROMPTS_vi.md`).

## 4. Acceptance Criteria (điều kiện hoàn thành Phase 0)

Tham chiếu "Điều kiện hoàn thành Phase 0" trong Runbook 01 (`01_phase0_ai_sdd_setup_V02.md`):

- [x] `CLAUDE.md` và `.claude/settings.json` đã được bố trí tại root repo — **đã xác nhận: cả 2 file tồn tại tại root, nội dung `.claude/settings.json` có đủ allow/ask/deny (xem `docs/phase0/security-gate.md`)**
- [x] `.gitignore` che các thông tin bí mật (`.env`, `secrets/`, license, cert...) — **đã xác nhận: `.gitignore` tại root có các dòng `.env`, `.env.*`, `env.local`, `secrets/`, `license/`, `*.pem`, `*.key`, `*.pfx`, `*.p12`, `*.snk`, `*.lic`; đây là bằng chứng độc lập với `.claude/settings.json` (2 lớp phòng vệ khác nhau: Git không track vs. Claude Code không đọc/ghi)**
- [x] Môi trường Python (venv) + `requirements.txt` đã cài đặt được — **đã xác nhận: `.venv` chạy Python 3.14.6; `openai` 2.49.0, `anthropic` 0.120.0, `python-dotenv` 1.2.2 đều đạt version tối thiểu**
- [x] `dotnet --info` đã chạy xác nhận .NET 10 LTS SDK khả dụng — **đã xác nhận: SDK 10.0.302, runtime 10.0.10 (AspNetCore.App/NETCore.App/WindowsDesktop.App)**
- [x] Có phương châm Secret Scan trước khi gửi review OpenAI — **đã định nghĩa tại `docs/phase0/security-gate.md`, và đã triển khai thực tế trong `scripts/prepare_review_inputs.ps1`/`.sh` + `scripts/openai_review_runner_sample.py` (`VALUE_LEAK_PATTERN` + kiểm tra đường dẫn file nguy hiểm, xem OI-009/OI-010)**
- [x] Có giới hạn rõ ràng về input được phép gửi cho OpenAI Review — **đã định nghĩa tại `docs/phase0/openai-review-operation.md`, đã kiểm chứng thực tế bằng lần chạy OpenAI Review thành công cho DEMO-000 (`docs/changes/DEMO-000/openai-review.json`)**
- [x] Có sự nhất quán giữa phân quyền Claude Code (`.claude/settings.json`) và công việc theo từng Day — **đã đối chiếu: danh sách allow/ask/deny của `.claude/settings.json` không mâu thuẫn với quy trình chu trình theo Day mô tả tại `docs/phase0/ai-sdd-operation-rule.md`**
- [x] Đã ghi rõ **người phán đoán (human)** để quyết định chuyển sang Phase 1 — **đã xác định: bm_tien chịu trách nhiệm Human Review & Approval**

## 5. Ràng buộc

- Không đưa thông tin S2, dữ liệu sản xuất chính thức, thông tin bí mật, thông tin quản lý HULFT thực tế, dữ liệu thực biểu mẫu, thông tin giấy phép vào bất kỳ tài liệu hay nội dung gửi AI/review nào.
- Không tự ý thêm đặc tả nghiệp vụ nào ngoài phạm vi Phase 0 nêu trên.
- OpenAI Review (khi áp dụng ở các Day sau) không phải là phê duyệt — chỉ con người quyết định.

## 6. Ghi chú

Đây là spec-pack cho một công việc thiết lập quy trình, không phải đặc tả nghiệp vụ F-GDC. Toàn bộ nội dung chỉ nhằm mục đích minh họa cách vận hành AI-SDD an toàn cho demo.
