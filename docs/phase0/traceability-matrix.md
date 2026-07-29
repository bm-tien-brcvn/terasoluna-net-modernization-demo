# Traceability Matrix

## Mục đích

Cho phép truy vết: mỗi Ticket ứng với những sản phẩm bàn giao nào, dựa trên prompt/tài liệu gốc nào, và trạng thái review/approval hiện tại. Phục vụ Human Final Review và việc đối chiếu khi có thay đổi phạm vi.

## Ma trận Ticket ↔ Sản phẩm bàn giao ↔ Nguồn gốc

| Ticket ID | Giai đoạn | Nguồn prompt/tài liệu gốc | Sản phẩm bàn giao chính | Trạng thái |
|---|---|---|---|---|
| DEMO-000 | Phase 0 | `01_phase0_ai_sdd_setup_V02.md` (Runbook 01 gốc) + `prompts/01_PHASE0_PROMPTS_vi.md` (P0-001) | `docs/changes/DEMO-000/spec-pack.md`, `open-issues.md`, `phase-status.md`; `docs/phase0/*.md` (8 file) | Draft — xem `docs/changes/DEMO-000/phase-status.md` |
| DEMO-001 … DEMO-020 | Phase 1 (Day 1–20) | `02_phase1_demo_development_V02.md` (Runbook 02 gốc) + `prompts/02_PHASE1_PROMPTS_vi.md` | `docs/changes/DEMO-0xx/spec-pack.md` theo từng Day (chưa khởi tạo) | Chưa bắt đầu |

## Ma trận Acceptance Criteria ↔ Bằng chứng (ví dụ DEMO-000)

| AC (spec-pack.md) | Bằng chứng | Vị trí ghi nhận |
|---|---|---|
| .NET 10 LTS SDK khả dụng | Output `dotnet --info` (SDK 10.0.302) | `open-issues.md` OI-001 |
| Python venv + requirements.txt | Output `pip list` (openai/anthropic/python-dotenv đủ version) | `open-issues.md` OI-002 |
| Người phán đoán (Human Approver) xác định | Xác nhận trực tiếp của người dùng: bm_tien | `open-issues.md` OI-003 |
| `RUNBOOK_DIR` được set | Output `reg query HKEY_CURRENT_USER\Environment` | `open-issues.md` OI-004 |

## Nguyên tắc cập nhật

- Mỗi khi một Ticket mới được khởi tạo (DEMO-001 trở đi), thêm một dòng vào bảng "Ticket ↔ Sản phẩm bàn giao" trước khi Plan được duyệt.
- Mỗi khi một Acceptance Criteria được đánh dấu đạt trong `spec-pack.md`, phải có dòng tương ứng trong bảng bằng chứng chỉ rõ bằng chứng nằm ở đâu — không tick AC mà không có bằng chứng truy vết được.
