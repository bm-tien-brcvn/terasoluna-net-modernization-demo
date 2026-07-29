# OpenAI Independent Review - Operation

## Mục đích

Định nghĩa khi nào và bằng cách nào chạy review độc lập bằng OpenAI trong quy trình AI-SDD của demo này, và làm rõ ranh giới thẩm quyền của review này.

## Nguyên tắc cốt lõi

**OpenAI Review không phải là phê duyệt (approval).** Đây chỉ là một góc nhìn review độc lập bổ sung, mang tính tham khảo. Quyết định chấp nhận hay từ chối thay đổi luôn thuộc về con người (Human Review/Approval), theo đúng CLAUDE.md mục 4 và mục 7.

## Khi nào chạy OpenAI Review

- Theo chu trình chuẩn mỗi Day của Phase 1 (`prompts/02_PHASE1_PROMPTS_vi.md`): sau khi Claude hoàn thành Self Review, trước bước Plan sửa đổi.
- Không bắt buộc cho các thay đổi thuần túy tài liệu nội bộ không ảnh hưởng kiến trúc/spec (ví dụ cập nhật nhỏ trong open-issues.md) — do người phụ trách quyết định theo từng trường hợp.

## Quy trình

1. Sau Self Review, chuẩn bị input bằng `scripts/prepare_review_inputs.ps1` / `.sh` — script tổng hợp diff/nội dung liên quan và loại bỏ thông tin nhạy cảm (xem `docs/phase0/security-gate.md`).
2. Xác nhận thủ công input đã sanitize sạch trước khi gửi (không tự động hoá bước xác nhận này).
3. Gọi review bằng `scripts/openai_review_runner_sample.py`, đối chiếu schema đầu ra tại `templates/openai_review_schema.json` (và `templates/gpt_review_schema.json` nếu áp dụng).
4. Kết quả review được ghi nhận làm input cho bước "Plan sửa đổi" — không tự động áp dụng thay đổi từ review.
5. Người phụ trách xem xét kết quả, quyết định mục nào chấp nhận, mục nào bỏ qua (có lý do), rồi mới chuyển sang Human Approval lần 2.

## Ghi nhận (Traceability)

Theo checklist mục 6 (Security/AI Governance) tại `checklists/HUMAN_REVIEW_CHECKLIST.md`, cần lưu lại: AI được sử dụng ở bước nào, lý do chấp nhận/từ chối đề xuất của review, và người đã thực hiện review — để phục vụ Human Review cuối cùng.
