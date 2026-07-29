# AI-SDD Operation Rule

## Mục đích

Quy tắc vận hành khi dùng Claude Code (và các công cụ AI khác) để phát triển demo hiện đại hóa TERASOLUNA.NET. Áp dụng cho mọi Ticket từ DEMO-000 đến DEMO-020.

## Quy tắc tuyệt đối (tham chiếu CLAUDE.md mục 4, 7 và `prompts/00_COMMON_CLAUDE_CODE_START_vi.md`)

1. **Luôn bắt đầu bằng Plan.** Không sửa file hay thực thi lệnh trước khi có Human Approval.
2. **Không xử lý thông tin cấm**: S2, dữ liệu sản xuất chính thức, thông tin bí mật, thông tin quản lý HULFT thực tế, dữ liệu thực biểu mẫu, thông tin giấy phép. Xem chi tiết tại `docs/phase0/security-gate.md`.
3. **Không tự ý thêm đặc tả ngoài Spec Pack.** Nếu phát sinh nhu cầu, ghi vào `docs/changes/<TICKET_ID>/open-issues.md` thay vì tự triển khai.
4. **OpenAI Review không phải là phê duyệt.** Chỉ con người quyết định áp dụng thay đổi hay không. Xem `docs/phase0/openai-review-operation.md`.
5. **Single Source of Truth** cho mỗi Ticket là `docs/changes/<TICKET_ID>/spec-pack.md`.

## Chu trình chuẩn cho mỗi Ticket/Day

Tham chiếu CLAUDE.md mục 7 (SDD Workflow) và `prompts/02_PHASE1_PROMPTS_vi.md`:

1. Đọc `CLAUDE.md` và docs liên quan (`docs/phase0/*`)
2. Đọc Spec Pack của Ticket (`docs/changes/<TICKET_ID>/spec-pack.md`)
3. Lập Plan (8 mục: mục đích, file cần đọc, file cần cập nhật, quy trình triển khai, quy trình test, góc nhìn review, điều kiện Stop/Ask, xác nhận không chạm thông tin cấm)
4. Chờ **Human Approval** trước khi thực thi
5. Thực thi thay đổi nhỏ, từng bước
6. Chạy test/kiểm chứng áp dụng được
7. Tự Self Review
8. Chuẩn bị input (sanitize) và chạy OpenAI Independent Review khi được yêu cầu
9. Lập Plan sửa đổi nếu cần, chờ **Human Approval** lần 2
10. Sửa đổi theo phản hồi, chờ **Human Final Review** ghi nhận kết quả

## Phân quyền Claude Code

Phân quyền thực thi lệnh/đọc-ghi file được cấu hình tại `.claude/settings.json` (allow/ask/deny). Mọi thao tác nằm ngoài phạm vi `allow` sẽ yêu cầu xác nhận thủ công (`ask`) hoặc bị chặn hẳn (`deny`). Quy tắc vận hành AI-SDD ở tài liệu này phải nhất quán với cấu hình đó — không đề xuất thao tác nằm trong danh sách `deny` (ví dụ: `git push`, `rm -rf`, truy cập cloud CLI, đọc `.env`/`secrets/**`/license/certificate).
