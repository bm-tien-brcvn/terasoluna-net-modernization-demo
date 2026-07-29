# Quality Gate

## Mục đích

Định nghĩa các tiêu chí và cổng kiểm soát chất lượng (gate) mà mỗi Ticket/Day phải vượt qua trước khi được coi là hoàn tất, theo đúng chu trình ở CLAUDE.md mục 7 và `prompts/02_PHASE1_PROMPTS_vi.md`.

## Gate cấp Phase

- **Phase 0 → Phase 1**: chỉ được chuyển khi toàn bộ Acceptance Criteria trong `docs/changes/DEMO-000/spec-pack.md` đạt, và có người phán đoán (human) xác nhận rõ ràng việc chuyển giai đoạn (xem OI-003 trong `open-issues.md`).
- **Mỗi Day trong Phase 1**: không được bắt đầu Day kế tiếp khi Day hiện tại chưa qua Human Final Review.

## Gate cấp Ticket/Day (lặp lại mỗi Day)

1. **Plan** — đúng 8 mục yêu cầu (xem `docs/phase0/ai-sdd-operation-rule.md`)
2. **Human Approval (lần 1)** — bắt buộc trước khi thực thi bất kỳ thay đổi nào
3. **Thực thi** — thay đổi nhỏ, có thể review từng bước
4. **Test/Kiểm chứng** — chạy được test áp dụng (unit test, build, hoặc kiểm tra thủ công khi không có test tự động). **Ghi chú riêng cho DEMO-000 (Phase 0)**: chưa có project/solution .NET nào trong repo (thuộc phạm vi Phase 1 trở đi), nên `dotnet test` báo lỗi `MSB1003` (không tìm thấy project/solution file) là **kết quả chấp nhận được, không phải lỗi cần sửa** ở giai đoạn này. Từ DEMO-001 (Day 1) trở đi, khi đã có project .NET thực tế, `dotnet test`/`dotnet build` phải chạy và pass thật, không còn được chấp nhận trạng thái lỗi này.
5. **Claude Self Review** — tự đối chiếu với Spec Pack và Acceptance Criteria
6. **OpenAI Independent Review** — theo `docs/phase0/openai-review-operation.md`
7. **Plan sửa đổi** (nếu có phát hiện từ review) — chờ **Human Approval (lần 2)**
8. **Sửa đổi** theo phản hồi đã duyệt
9. **Human Final Review** — đối chiếu `checklists/HUMAN_REVIEW_CHECKLIST.md`

## Tiêu chí Human Final Review

Dùng `checklists/HUMAN_REVIEW_CHECKLIST.md` (9 nhóm) làm chuẩn:

1. Spec — đúng AC, không thêm đặc tả tùy tiện, có ghi rõ đây không phải đặc tả F-GDC thật
2. Architecture — phân tách trách nhiệm ASP.NET Core / Application Service / Repository, phân biệt EF Core / Dapper
3. Legacy .NET Demo — không phủ nhận tài sản hiện hành, có phương châm chuyển đổi VB.NET → C#
4. SQL/DB — nhất quán với SQL Server hiện hành, có phân loại nguồn SQL
5. ExcelCreator/HULFT — có góc nhìn kiểm tra DLL/API/license, không coi HULFT chỉ là xuất file đơn thuần
6. Security/AI Governance — không có S2/bí mật/dữ liệu production, đã secret-scan trước review OpenAI
7. Test/Comparison — có test chính thường/bất thường/biên, có so sánh hiện-mới khi áp dụng
8. Demo Readiness — có thể khởi động từ README, có kịch bản demo, không gây hiểu nhầm là đặc tả thật
9. Finalization — có quy trình đóng gói/checksum khi tới giai đoạn hoàn thiện

## Không đạt gate thì xử lý thế nào

Nếu bất kỳ mục nào trong Acceptance Criteria hoặc checklist không đạt, Ticket/Day đó **không được coi là hoàn tất**. Việc chưa đạt phải được ghi vào `open-issues.md` của Ticket tương ứng, không được bỏ qua ngầm.
