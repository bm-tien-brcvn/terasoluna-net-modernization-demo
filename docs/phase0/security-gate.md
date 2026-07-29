# Security Gate

## Mục đích

Định nghĩa rõ loại thông tin không bao giờ được đưa vào AI (Claude Code, OpenAI Review) hoặc lưu trong repo demo này, và cơ chế kỹ thuật/quy trình để ngăn rò rỉ.

## Danh mục thông tin cấm (tham chiếu CLAUDE.md mục 5)

- Dữ liệu khách hàng thực (S2 information)
- Chuỗi kết nối (connection string) thật
- Bí mật, khóa API, chứng chỉ (certificate)
- Thông tin quản lý HULFT thực tế (HULFT-HUB/HULFT8 production management info)
- Dữ liệu thực của báo biểu (report) sinh ra bởi ExcelCreator
- Khóa giấy phép (license key)
- Thông tin xác thực (credential) môi trường production

## Cơ chế chặn kỹ thuật hiện có

Đối chiếu `.claude/settings.json` (đã cấu hình tại root repo):

- **deny (Read)**: `./.env`, `./.env.*`, `./secrets/**`, `./license/**`, `**/*.pem`, `**/*.key`, `**/*.pfx`, `**/*.p12`, `**/*.lic`
- **deny (Bash)**: `cat .env*`, `cat secrets/*`, `grep -R * .env*`, `grep -R * secrets*`, `curl *`, `wget *`, `git push*`, `rm -rf *`, và các cloud CLI (`kubectl`, `terraform`, `az`, `aws`, `gcloud`)
- **ask (yêu cầu xác nhận thủ công)**: các thao tác có khả năng ảnh hưởng hệ thống hoặc ghi dữ liệu (`git add/commit`, `docker`, `python`, `pip`, `dotnet new/add/run/ef`, `zip`, tính checksum)

Các quy tắc này là hàng rào kỹ thuật ở tầng Claude Code; không được nới lỏng khi thực hiện các Day của Phase 1 trừ khi có quyết định rõ ràng của con người và ghi nhận lại trong open-issues.

## Quy trình Secret Scan trước khi gửi OpenAI Review

1. Trước khi gọi bất kỳ API review ngoài (OpenAI) nào, phải chạy script chuẩn bị input: `scripts/prepare_review_inputs.ps1` (Windows) hoặc `scripts/prepare_review_inputs.sh` (bash) — các script này có nhiệm vụ tổng hợp và sanitize nội dung trước khi gửi đi.
2. Người thực hiện xác nhận thủ công rằng nội dung chuẩn bị gửi đi không chứa bất kỳ mục nào trong "Danh mục thông tin cấm" ở trên.
3. Chỉ sau khi xác nhận sạch, mới được gọi review runner (`scripts/openai_review_runner_sample.py`).
4. Nếu phát hiện nghi ngờ rò rỉ ở bất kỳ bước nào, dừng ngay và báo cho người phụ trách — không tự ý tiếp tục gửi.

## Ghi chú

Legacy .NET Demo trong `legacy-net-demo/` là tài sản giả lập — không chứa dữ liệu/spec F-GDC thật, nhưng vẫn phải tuân theo quy tắc trên vì đây là chính sách chung của repo, không chỉ áp dụng riêng cho dữ liệu thật.
