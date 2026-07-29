# Development Environment

## Mục đích

Ghi lại môi trường phát triển đã được xác nhận cho dự án demo này, làm bằng chứng cho Acceptance Criteria "Môi trường thực thi Python/API" và "Xác nhận .NET SDK" của Runbook 01, mục 4–5.

## .NET SDK

- **Đường dẫn cài đặt**: `C:\Program Files\dotnet`
- **SDK**: `10.0.302`
- **Runtime**: `Microsoft.AspNetCore.App`, `Microsoft.NETCore.App`, `Microsoft.WindowsDesktop.App` — đều bản `10.0.10`
- **`global.json`**: cố định major version .NET 10 tại root repo (`global.json`), phiên bản SDK thực tế có thể mới hơn theo môi trường máy — đúng ghi chú tại Runbook 01 mục 5.
- **PATH**: đã thêm `C:\Program Files\dotnet` vào PATH cấp User để gọi trực tiếp `dotnet` từ terminal.

## Python

- **venv**: `.venv/` tại root repo, Python `3.14.6`
- **Package đã cài (`requirements.txt`)**:
  - `openai` 2.49.0 (yêu cầu ≥1.0.0)
  - `anthropic` 0.120.0 (yêu cầu ≥0.35.0)
  - `python-dotenv` 1.2.2 (yêu cầu ≥1.0.0)
- **File biến môi trường cục bộ**: `env.local` (tạo từ `env.local.template`), không commit vào Git — đã chặn qua `.gitignore`/`.claude/settings.json` (xem `docs/phase0/security-gate.md`).

## Biến môi trường bổ sung

- `RUNBOOK_DIR` — set persistent cấp User, trỏ tới `C:\Tien_Brycen\BSW(TERASOLUNA C#)\runbook-tools\BSW_TERASOLUNA_NET_AI_SDD_Runbook_V02` (thư mục gói Runbook gốc đã giải nén). Không được script/config nào trong repo demo tham chiếu — chỉ phục vụ tra cứu tài liệu gốc khi cần đối chiếu.

## Hệ điều hành

- Windows 10 Pro (10.0.19045), kiến trúc x64.

## Ghi chú

Toàn bộ thông tin trên là bằng chứng đã được xác minh trực tiếp bằng lệnh (`dotnet --info`, `pip list`, `reg query`) trong quá trình xử lý `docs/changes/DEMO-000/open-issues.md` (OI-001, OI-002, OI-004). Không có giá trị nào ở đây là giả định.
