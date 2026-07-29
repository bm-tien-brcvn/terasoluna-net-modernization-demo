# Open Issues - DEMO-000

Các điểm chưa có câu trả lời trong Spec Pack hoặc trong tài liệu Runbook nguồn. Không tự suy diễn hoặc quyết định thay — cần con người xác nhận trước khi đóng Phase 0.

## OI-001: Xác nhận môi trường .NET 10 SDK — ĐÃ GIẢI QUYẾT

- **Mô tả**: Spec Pack yêu cầu `dotnet --info` xác nhận .NET 10 LTS SDK khả dụng trên máy phát triển.
- **Kết quả kiểm tra lần 2 (sau khi cài đặt)**: `dotnet.exe` tại `C:\Program Files\dotnet\dotnet.exe`. SDK: `10.0.302`. Runtime: `Microsoft.AspNetCore.App`, `Microsoft.NETCore.App`, `Microsoft.WindowsDesktop.App` đều bản `10.0.10`. Đã cập nhật ô Acceptance Criteria tương ứng trong `spec-pack.md` thành đạt.
- **Lưu ý còn lại (không chặn gate)**: PATH của phiên Git Bash hiện tại chưa có `dotnet` trong PATH (phải gọi qua đường dẫn đầy đủ). Nếu cần gõ `dotnet` trực tiếp trong terminal, hãy mở terminal mới sau khi cài đặt, hoặc kiểm tra biến môi trường PATH hệ thống có trỏ tới `C:\Program Files\dotnet` hay chưa.

## OI-002: Xác nhận môi trường Python (venv + requirements.txt) — ĐÃ GIẢI QUYẾT

- **Mô tả**: Runbook 01 yêu cầu tạo Python venv và cài `requirements.txt` (dùng cho `scripts/*.py` hỗ trợ review OpenAI).
- **Kết quả kiểm tra**: `.venv\Scripts\python.exe --version` → Python 3.14.6. `pip list` xác nhận đủ 3 package yêu cầu: `openai` 2.49.0 (≥1.0.0), `anthropic` 0.120.0 (≥0.35.0), `python-dotenv` 1.2.2 (≥1.0.0). Đã cập nhật ô Acceptance Criteria tương ứng trong `spec-pack.md` thành đạt.

## OI-003: Xác định "người phán đoán" (human) cho gate chuyển Phase 1 — ĐÃ GIẢI QUYẾT

- **Mô tả**: CLAUDE.md và Runbook 01 yêu cầu có người cụ thể chịu trách nhiệm quyết định "Approved" để chuyển từ Phase 0 sang Phase 1.
- **Kết quả**: **bm_tien** là người chịu trách nhiệm Human Review & Approval cho dự án demo này (Phase 0→1 và các gate Human Approval/Human Final Review theo từng Day của Phase 1). Đã cập nhật `spec-pack.md`.

## OI-004: Giá trị `RUNBOOK_DIR` và vị trí lưu bản ZIP gói Runbook gốc — ĐÃ GIẢI QUYẾT

- **Mô tả**: Bước 2 của "thứ tự thực hiện" trong Runbook 00 yêu cầu set biến môi trường `RUNBOOK_DIR`.
- **Kết quả**: Đã set persistent (User-level) bằng `setx RUNBOOK_DIR "C:\Tien_Brycen\BSW(TERASOLUNA C#)\runbook-tools\BSW_TERASOLUNA_NET_AI_SDD_Runbook_V02"`. Đã xác nhận qua `reg query "HKEY_CURRENT_USER\Environment" /v RUNBOOK_DIR` rằng giá trị được lưu đúng. Lưu ý: cần mở terminal/VS Code mới để phiên làm việc nhận được giá trị này (không ảnh hưởng repo demo vì `RUNBOOK_DIR` không được script/config nào trong repo tham chiếu).

## OI-005: Lỗi `git diff` rỗng trong `prepare_review_inputs.ps1`/`.sh` — ĐÃ GIẢI QUYẾT

- **Mô tả**: Khi chạy Bước 2 của quy trình OpenAI Review (`scripts/prepare_review_inputs.ps1`) cho DEMO-000, `tmp/git_diff.txt` sinh ra rỗng (0 byte). Nguyên nhân: `git diff` (không cờ) chỉ so sánh file đã được Git track, không hiển thị file mới hoàn toàn (untracked) — toàn bộ 11 file của DEMO-000 đều chưa từng `git add`. Lỗi này không riêng cho DEMO-000, mà ảnh hưởng mọi Ticket/Day sau này mỗi khi tạo file mới.
- **Kết quả**: Đã sửa cả `scripts/prepare_review_inputs.ps1` (dòng 2) và `scripts/prepare_review_inputs.sh` (dòng 5): thêm `git add -A` trước khi diff, đổi `git diff` → `git diff --cached` để bắt được cả file mới. Không thay đổi logic secret-scan (`$denyPattern`/`DENY_PATTERN`) của 2 script.
- **Vấn đề phụ đã gặp và xử lý riêng**: PowerShell chặn chạy `.ps1` chưa ký số (`UnauthorizedAccess`/`PSSecurityException`) — chạy bằng `powershell -ExecutionPolicy Bypass -File .\scripts\prepare_review_inputs.ps1` (chỉ áp dụng cho lần chạy đó, không đổi policy hệ thống).

## OI-006: Xác nhận thủ công false positive của Secret Scan trong `tmp/git_diff.txt` — ĐÃ XÁC NHẬN

- **Mô tả**: Sau khi sửa OI-005, chạy lại `prepare_review_inputs.ps1` thì `$denyPattern` báo khớp (`Write-Error`, `exit 2`) trên `tmp/git_diff.txt`.
- **Kết quả rà soát (Grep toàn bộ dòng khớp)**: 33 dòng khớp, toàn bộ đều là: (1) danh sách pattern cấm trong `.claude/settings.json`/`.gitignore` (ví dụ `*.pem`, `*.env`, `*.lic`...), (2) tài liệu chính sách đang *mô tả* các pattern cấm (`security-gate.md`, `spec-pack.md`, `CLAUDE.md`), (3) `env.local.template` chỉ có `OPENAI_API_KEY=`/`ANTHROPIC_API_KEY=` **rỗng** (placeholder, không có giá trị thật), (4) chính literal regex pattern nằm trong mã nguồn 3 script review. Không có giá trị secret thật nào.
- **Xác nhận của Human Approver (bm_tien)**: Đã xác nhận qua câu hỏi trực tiếp — toàn bộ là false positive, không có secret thật. (Ghi nhận ngày xác nhận: phiên làm việc hiện tại.)
- **Lưu ý cho các Ticket sau**: `checklists/HUMAN_REVIEW_CHECKLIST.md` cũng chứa chữ `.env` (mục 6) nên script Python `openai_review_runner_sample.py` (hàm `ensure_safe()`) nhiều khả năng sẽ tự chặn lại tương tự ở Bước 3 — cần lặp lại đúng quy trình xác nhận thủ công này (không tự động bỏ qua) mỗi khi gặp lại tình huống tương tự.

## OI-007: Lỗi vỡ font (mojibake) trong `tmp/git_diff.txt`/`tmp/test_results.txt` — ĐÃ GIẢI QUYẾT

- **Mô tả**: Output của `git diff --cached` và `dotnet test` bị vỡ font (ký tự CJK/tiếng Việt bị hiển thị sai) khi ghi ra `tmp/*.txt`. Nguyên nhân: PowerShell giải mã byte stream của tiến trình con theo bảng mã console hiện tại (OEM 932 - Shift-JIS trên Windows tiếng Nhật), trong khi `git.exe`/`dotnet.exe` xuất output thật là UTF-8.
- **Kết quả**: Đã sửa `scripts/prepare_review_inputs.ps1` — thêm 2 dòng đầu file: `[Console]::OutputEncoding = [System.Text.Encoding]::UTF8` và `$OutputEncoding = [System.Text.Encoding]::UTF8`. Không sửa `scripts/prepare_review_inputs.sh` (Linux/macOS không gặp vấn đề này).
- **Xác nhận sau khi chạy lại**: `tmp/test_results.txt` hiển thị đúng tiếng Nhật; `tmp/git_diff.txt` (1918 dòng) hiển thị đúng tiếng Việt có dấu. Không còn ký tự lạ.
- **Không ảnh hưởng OI-006**: các từ khóa deny-pattern (`API_KEY`, `.env`, `SECRET`...) đều thuộc ASCII, không bị mojibake, nên kết quả xác nhận false positive ở OI-006 vẫn đúng.

## OI-008: Xác nhận false positive của Secret Scan trong `scripts/openai_review_runner_sample.py` (input `spec_pack`) — ĐÃ XÁC NHẬN

- **Mô tả**: Chạy Bước 3 (`openai_review_runner_sample.py`), hàm `ensure_safe()` chặn (`RuntimeError`) ngay ở input `spec_pack` (`docs/changes/DEMO-000/spec-pack.md`).
- **Kết quả rà soát (Grep)**: 2 dòng khớp — dòng 42 (nhắc `.env`/`secrets/` như ví dụ trong danh sách pattern cấm của `.gitignore`), dòng 45 (nhắc "Secret Scan" như tên mục Acceptance Criteria). Cả 2 đều là văn bản chính sách, không phải secret thật.
- **Xác nhận của Human Approver (bm_tien)**: Đã xác nhận qua câu hỏi trực tiếp — false positive, không có secret thật.
- **Quyết định xử lý hệ thống**: Human Approver chọn **không sửa code** `ensure_safe()`/`openai_review_runner_sample.py` — giữ nguyên cơ chế chặn-cứng-dừng-ở-match-đầu-tiên. Xử lý bằng cách lặp lại xác nhận thủ công từng lần script dừng lại, không thêm cờ override vào script.
- **Dự kiến các input tiếp theo sẽ bị chặn tương tự**: `review_checklist` (`checklists/HUMAN_REVIEW_CHECKLIST.md`, chứa chữ `.env`), có thể `git_diff` (đã xác nhận false positive ở OI-006, nhưng script Python quét lại độc lập nên sẽ chặn lại lần nữa) — sẽ xử lý xác nhận riêng cho từng lần khi phát sinh.
- **Phát hiện thêm**: `tmp/git_diff.txt` sẽ luôn bị chặn ở bước này với DEMO-000, vì diff bao gồm nội dung thật của `.claude/settings.json`/`.gitignore` — 2 file này bắt buộc phải chứa đúng các chuỗi `.env`/`*.pem`/`*.lic`... như chức năng thật (deny-list), không thể viết khác đi. Loại `git_diff` khỏi input sẽ làm mất phần quan trọng nhất của review → không có cách nào hoàn thành Bước 3 một cách có ý nghĩa mà không sửa code `ensure_safe()`.
- **Quyết định của Human Approver (bm_tien)**: Tạm dừng OpenAI Independent Review (Bước 3) cho DEMO-000 do hạn chế công cụ nêu trên. Chuyển sang **Human Review trực tiếp** (theo `checklists/HUMAN_REVIEW_CHECKLIST.md`) để tiếp tục Phase 0, không chờ OpenAI Review nữa. Việc sửa `ensure_safe()` (nếu cần) sẽ được quyết định riêng, không chặn việc Approve Phase 0.

## OI-009: Sửa gốc logic quét secret trong `ensure_safe()` — ĐÃ GIẢI QUYẾT, OpenAI Review đã chạy thành công

- **Mô tả**: Theo yêu cầu của Human Approver (bm_tien), thay vì thêm cổng xác nhận thủ công (override), đã sửa trực tiếp `scripts/openai_review_runner_sample.py` để bộ quét tự phân biệt "nhắc tên pattern cấm trong văn bản chính sách" (an toàn) với "chứa giá trị/file bí mật thật" (nguy hiểm).
- **Thay đổi**: Thay `DENY_PATTERN` (từ khóa trần) bằng 2 kỹ thuật:
  1. `VALUE_LEAK_PATTERN` — chỉ khớp khi từ khóa credential (`Password=`, `User ID=`, `API_KEY`, `SECRET`, `HULFT_PASSWORD`) đi kèm giá trị thật (dấu `=`/`:` + chuỗi ký tự không chứa `|`/`\`, đủ dài) — áp dụng cho mọi input.
  2. `check_dangerous_paths()` — chỉ áp dụng cho input `git_diff`, kiểm tra dòng tiêu đề `diff --git a/X b/X` xem file `X` có phải `.env`/`.pfx`/`.pem`/`.p12`/`.lic`/nằm trong `secrets/` hay không (file thật bị thêm vào Git), thay vì quét toàn văn bản.
- **Phát hiện phụ trong quá trình sửa**: Phiên bản đầu của `VALUE_LEAK_PATTERN` tự khớp nhầm vào chính mã nguồn regex (`Password=|User ID=...` — dấu `|` sau `Password=` thỏa mãn điều kiện "giá trị thật"). Đã sửa bằng cách loại trừ ký tự `|` và `\` khỏi lớp ký tự giá trị.
- **Kiểm chứng đã thực hiện**:
  1. Chuỗi test dạng "key=giá trị giống thật" (không phải secret thật, chỉ dùng cục bộ để test, không lưu ở đây) → vẫn bị bắt (không làm yếu bảo vệ)
  2. Văn bản chính sách (`.gitignore`, `Secret Scan`, mã nguồn regex cũ và mới) → không còn bị chặn nhầm
  3. File `.env` giả lập trong dòng tiêu đề git diff → vẫn bị bắt đúng
  4. Chạy thật `scripts/openai_review_runner_sample.py --ticket-id DEMO-000` → **không còn RuntimeError**, gọi API OpenAI thành công, ghi kết quả vào `docs/changes/DEMO-000/openai-review.json`
- **Kết quả OpenAI Review thật**: `overall_verdict = "changes_requested"` (không có lỗi bảo mật nghiêm trọng, nhưng có 7 findings cần xem xét — 3 major, 3 minor, 1 question). Xem chi tiết đầy đủ tại `docs/changes/DEMO-000/openai-review.json`. Các finding chính: (F-001) AC trong `spec-pack.md` chưa tick dù nội dung đã có; (F-002) số file thực tế vượt quá phạm vi "đúng 11 file"; (F-003) xác nhận đúng vấn đề bộ quét secret cũ đã gây false positive (khớp với OI-006); (F-004) `spec-pack.md` nhầm lẫn 2 lớp phòng vệ `.gitignore` vs `.claude/settings.json`; (F-005) `prepare_review_inputs.ps1`/`.sh` chạy `git add -A` làm đổi trạng thái staged ngoài ý muốn; (F-006) `test_results` lỗi cần ghi rõ là chấp nhận được ở Phase 0; (F-007) câu hỏi về phạm vi `global.json`.
- **Quyết định tiếp theo**: Chờ Human Approver (bm_tien) quyết định xử lý từng finding trên trước khi Approve Phase 0.

## OI-010: Port logic quét mới sang `prepare_review_inputs.ps1`/`.sh` + 2 lỗi phát sinh thêm — ĐÃ GIẢI QUYẾT

- **Mô tả**: Theo yêu cầu Human Approver, port cùng logic `VALUE_LEAK_PATTERN` + kiểm tra đường dẫn file nguy hiểm (đã áp dụng cho `openai_review_runner_sample.py` ở OI-009) sang `scripts/prepare_review_inputs.ps1` và `.sh`, thay cho `$denyPattern`/`DENY_PATTERN` cũ (từ khóa trần).
- **Phát hiện thêm #1 (self-inflicted)**: Comment tiếng Việt mới dịch trong `openai_review_runner_sample.py` có ví dụ minh họa `"Password=|User ID=..."` — dấu ba chấm (không phải chữ/số) vô tình thỏa mãn lớp ký tự giá trị cũ. **Sửa**: yêu cầu giá trị phải bắt đầu bằng ký tự chữ/số (`[A-Za-z0-9]`) thay vì chấp nhận bất kỳ ký tự nào ngoài `|`/`\`.
- **Phát hiện thêm #2**: `env.local.template` có `OPENAI_API_KEY=` (giá trị rỗng, xuống dòng ngay) rồi tới `OPENAI_REVIEW_MODEL=...` — vì `\s*` quanh dấu `=` cho phép nhảy qua dấu xuống dòng, pattern nhầm lấy tên biến dòng sau làm giá trị của dòng trước. **Sửa**: giới hạn khoảng trắng quanh `=`/`:` chỉ còn space/tab (`[ \t]*`), không cho phép xuống dòng.
- **Phát hiện thêm #3**: Chính mục OI-009 (bản ghi trước) trích dẫn nguyên văn chuỗi test giống secret thật (`Password=` + giá trị thực tế) làm bằng chứng kiểm chứng — khiến `git_diff` (chứa nội dung `open-issues.md`) bị chặn đúng theo thiết kế (đây không phải bug của bộ quét, mà do cách viết tài liệu). **Sửa**: đổi cách mô tả trong OI-009 để không còn chuỗi giống secret thật, chỉ mô tả bằng lời.
- **Bài học rút ra**: Từ nay khi viết ví dụ/bằng chứng trong tài liệu, không dùng chuỗi trông giống secret thật (kèm giá trị cụ thể) — chỉ mô tả bằng lời hoặc dùng placeholder rõ ràng không có cấu trúc `key=giá_trị_hợp_lệ`.
- **Kiểm chứng cuối cùng**: Test riêng cả 2 script (Python `.venv/Scripts/python.exe`, Bash `grep -E`) với 5 kịch bản (secret thật, chuỗi rỗng+xuống dòng, văn bản chính sách, ví dụ dấu ba chấm) → tất cả đúng như kỳ vọng. Quét lại toàn bộ file trong `git ls-files` bằng `VALUE_LEAK_PATTERN` → 0 hit. Chạy thật `powershell -ExecutionPolicy Bypass -File ./scripts/prepare_review_inputs.ps1` cho DEMO-000 → **thành công**, không còn lỗi, in ra "Review inputs prepared: tmp/git_diff.txt, tmp/test_results.txt".
- **Ngoài phạm vi**: Không đổi thêm gì ở `openai_review_runner_sample.py` ngoài phần đã sửa ở OI-009 và 2 phát hiện thêm trên.

## OI-011: Khôi phục staging area sau khi lấy git diff (F-005 của OpenAI Review) — ĐÃ GIẢI QUYẾT

- **Mô tả**: OpenAI Review (finding F-005) chỉ ra `prepare_review_inputs.ps1`/`.sh` chạy `git add -A` để lấy diff nhưng để lại toàn bộ file ở trạng thái staged sau khi chạy xong — có thể ghi đè ý định staging riêng của người dùng nếu họ đang chuẩn bị commit dở dang.
- **Thay đổi**: Thêm `git reset | Out-Null` (`.ps1`) / `git reset > /dev/null 2>&1 || true` (`.sh`) ngay sau khi lấy xong `git diff --cached`, kèm thông báo `"Note: staging area has been reset after capturing diff."` cho người dùng biết.
- **Kiểm chứng đã thực hiện**: Ghi lại `git status --short` trước khi chạy (42 file ở trạng thái `A `/staged) → chạy `powershell -ExecutionPolicy Bypass -File ./scripts/prepare_review_inputs.ps1` → `git status --short` sau khi chạy xong: toàn bộ quay về `??` (untracked/chưa stage), không còn file nào staged. `tmp/git_diff.txt` vẫn đầy đủ nội dung (2905 dòng) — không bị ảnh hưởng vì lệnh `git reset` chạy sau khi đã lấy diff xong.
- **Giới hạn đã biết**: `git reset` bỏ stage toàn bộ, nên nếu người dùng đã cố ý `git add` riêng một số file trước khi chạy script, các file đó cũng bị bỏ stage theo — không khôi phục chính xác 100% trạng thái cũ, nhưng an toàn hơn nhiều so với để nguyên toàn bộ ở trạng thái staged.

## OI-012: Xử lý F-006 và F-007 của OpenAI Review — ĐÃ GIẢI QUYẾT

- **F-006 (minor, test)**: `test_results` báo lỗi `MSB1003` (không có project/solution .NET) cần ghi rõ là chấp nhận được ở Phase 0. **Đã sửa**: thêm ghi chú vào `docs/phase0/quality-gate.md` mục "Gate cấp Ticket/Day" bước 4 (Test/Kiểm chứng) — xác nhận rõ đây là kết quả chấp nhận được cho riêng DEMO-000, và từ DEMO-001 trở đi bắt buộc phải build/test pass thật, không còn được chấp nhận lỗi này.
- **F-007 (question)**: `global.json` chưa rõ tính vào phạm vi DEMO-000 hay chuẩn bị cho Day 6. **Kết quả**: Human Approver (bm_tien) xác nhận `global.json` thuộc **Nhóm 2** (hạ tầng/template Phase 0) — đã được liệt kê sẵn trong Nhóm 2 của `spec-pack.md` khi xử lý F-002, không cần sửa thêm.
- **Trạng thái tổng thể 7 finding của OpenAI Review**: F-001 → F-007 đều đã xử lý xong (F-003 xử lý ở OI-009/010, F-001/F-002/F-004/F-005/F-006/F-007 xử lý ở lượt này).

## Phase 0 Approval — ĐÃ APPROVED

- **Quyết định**: Human Approver **bm_tien** xác nhận Approve toàn bộ Phase 0 (DEMO-000), làm tiền đề để bắt đầu DEMO-001 (Day 1 của Phase 1).
- **Căn cứ**: 12/12 Open Issues (OI-001~OI-012) đã giải quyết/xác nhận; 8/8 Acceptance Criteria trong `spec-pack.md` đã tick `[x]`; OpenAI Independent Review đã chạy thành công và cả 7 finding (F-001~F-007) đã xử lý; 11/11 sản phẩm bàn giao chuyển trạng thái Approved (xem `phase-status.md`).
- **Chưa thực hiện**: Chưa commit các thay đổi vào Git (repo hiện chưa có commit nào) — cần xác nhận riêng trước khi thực hiện, theo Git Safety Protocol.
