# Artifact Governance

## Mục đích

Quy định cách quản lý các "sản phẩm bàn giao" (artifact) của quy trình AI-SDD — spec pack, tài liệu phase0, checklist, kết quả review — để đảm bảo luôn có một bản chính thức duy nhất (Single Source of Truth) và lịch sử thay đổi rõ ràng.

## Nguyên tắc

1. **Single Source of Truth**: với mỗi Ticket, `docs/changes/<TICKET_ID>/spec-pack.md` là bản chính thức duy nhất mô tả phạm vi và Acceptance Criteria. Không tạo bản sao/spec rải rác ở nơi khác.
2. **Trạng thái artifact** theo dõi tại `docs/changes/<TICKET_ID>/phase-status.md` (xem mẫu tại `docs/changes/DEMO-000/phase-status.md`): Draft → Reviewed → Approved.
3. **Open Issues tách biệt khỏi Spec Pack**: mọi điểm chưa quyết định, chưa xác nhận được, đều nằm ở `docs/changes/<TICKET_ID>/open-issues.md`, không được lẫn vào nội dung Spec Pack chính thức cho tới khi đã giải quyết.
4. **Không sửa artifact đã Approved trực tiếp**: nếu phát sinh thay đổi sau khi một artifact đã Approved, tạo mục cập nhật mới (ghi rõ lý do, ngày, người duyệt) thay vì âm thầm sửa đè — đảm bảo truy vết được (xem `docs/phase0/traceability-matrix.md`).
5. **Tài liệu `docs/phase0/*` là chính sách dùng chung cho toàn bộ dự án** (không gắn với một Ticket riêng lẻ) — thay đổi các tài liệu này ảnh hưởng tới toàn bộ Ticket sau đó, nên cần Human Approval như một Ticket độc lập.
6. **Kết quả OpenAI Review là artifact phụ trợ, không phải SSOT**: lưu tạm để tham khảo trong quá trình xử lý Ticket, không thay thế Spec Pack hay quyết định của con người (xem `docs/phase0/openai-review-operation.md`).

## Vị trí lưu trữ

```text
docs/
  changes/<TICKET_ID>/
    spec-pack.md       # SSOT phạm vi + AC của Ticket
    open-issues.md      # Điểm mở của Ticket
    phase-status.md     # Trạng thái Draft/Reviewed/Approved của Ticket
  phase0/
    *.md                 # Chính sách dùng chung toàn dự án (không đổi theo từng Ticket)
```
