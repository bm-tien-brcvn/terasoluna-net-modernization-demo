# Context Loading Policy

## Mục đích

Định nghĩa AI (Claude Code) được phép đọc những gì và không được đọc những gì trong từng bước làm việc, nhằm giảm rủi ro vô tình nạp phải thông tin cấm (xem `docs/phase0/security-gate.md`) và tránh nạp thừa ngữ cảnh không liên quan tới Ticket đang xử lý.

## Nguyên tắc nạp ngữ cảnh

1. **Chỉ đọc trong phạm vi Ticket đang xử lý.** Với mỗi Ticket, đọc tối thiểu: `CLAUDE.md`, `docs/phase0/*` liên quan, `docs/changes/<TICKET_ID>/spec-pack.md` và `open-issues.md` của chính Ticket đó. Không cần đọc spec-pack của các Ticket khác trừ khi có phụ thuộc rõ ràng (ví dụ Day sau tham chiếu thiết kế DB của Day trước).
2. **Không tự ý đọc và áp dụng nội dung `prompts/*.md` khi chưa được người dùng cung cấp.** Các prompt theo số thứ tự (00, P0-001, từng Day của Phase 1, review prompts) là bước do con người chủ động đưa ra theo từng thời điểm — AI không tự tìm và thực thi nội dung prompt tiếp theo thay người dùng.
3. **Không đọc các đường dẫn nằm trong danh sách `deny` của `.claude/settings.json`** (`.env`, `secrets/**`, `license/**`, các file khóa/chứng chỉ) trong bất kỳ hoàn cảnh nào.
4. **Không đọc dữ liệu ngoài phạm vi repo demo** (ví dụ tài liệu đặc tả F-GDC thật, nếu có) trừ khi người dùng chủ động cung cấp và xác nhận đó là thông tin được phép dùng.
5. **Ưu tiên đọc tài liệu đã qua xử lý (spec-pack, docs/phase0) hơn là đọc trực tiếp toàn bộ Runbook gốc** khi thực hiện công việc thường ngày — tài liệu Runbook gốc (`RUNBOOK_DIR`) chỉ nên tham chiếu khi cần đối chiếu tính đầy đủ/phát hiện khác biệt, và cũng cần có sự đồng ý của người dùng trước khi dựa vào đó để thay đổi phạm vi công việc.

## Áp dụng

Chính sách này áp dụng cho mọi Ticket từ DEMO-000 trở đi. Vi phạm chính sách (ví dụ tự ý đọc và thực thi một prompt chưa được cung cấp) cần được ghi nhận là bài học và cập nhật lại chính sách nếu cần.
