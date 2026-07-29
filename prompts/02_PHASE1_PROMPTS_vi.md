# 02 Phase 1 - Phát triển Demo Thay thế TERASOLUNA.NET V02

Phase 1 là giai đoạn tạo demo Thay thế TERASOLUNA.NET dành cho F-GDC/Kế hoạch trung hạn sản phẩm. Đích lấy là **cố định .NET 10 LTS**.

Mỗi Day nhất định phải tiến hành theo thứ tự sau.

```text
Plan → Human Approval → Thực thi → Test/Kiểm chứng → Claude Self Review → prepare_review_inputs → OpenAI Independent Review → Plan sửa đổi → Human Approval → Sửa đổi → Human Final Review
```

---

## Chung: Prompt bắt đầu Day

```text
<variables>
TICKET_ID: {{TICKET_ID}}
TICKET_TITLE: {{TICKET_TITLE}}
TARGET_SCOPE: {{TARGET_SCOPE}}
CHANGE_TYPE: {{CHANGE_TYPE}}
MODE: Standard
PRIMARY_RISK: {{PRIMARY_RISK}}
</variables>

Dựa trên tiền đề CLAUDE.md, .claude/settings.json, docs/phase0/*, docs/changes/{{TICKET_ID}}/spec-pack.md, hãy đưa ra Plan công việc hôm nay.
Không sửa・thực thi lệnh trước khi được phê duyệt.

Đầu ra:
1. Mục đích hôm nay
2. File cần đọc
3. File cần cập nhật
4. Quy trình triển khai/sinh
5. Quy trình test
6. Góc nhìn review
7. Điều kiện Stop/Ask
8. Xác nhận để không chạm vào thông tin cấm đưa vào AI
```

---

## Day 1 DEMO-001 Xác định mục đích・phạm vi demo

Đối tượng tạo:
- `docs/changes/DEMO-001/spec-pack.md`
- `docs/demo/00_overview.md`
- `docs/demo/scope.md`
- `docs/demo/assumptions-and-constraints.md`

AC (điều kiện chấp nhận):
- Mục đích demo có thể giải thích trong 1 câu
- Đã ghi rõ 3 cấu trúc: Legacy .NET Demo / Modernized .NET 10 Demo / Migration & Comparison Demo
- Đã ghi rõ nghiệp vụ mini kế hoạch trung hạn sản phẩm không phải đặc tả thực tế F-GDC
- Đã ghi rõ thuộc tính cơ bản của F-GDC (xây dựng 2010, 60 người dùng, không đối tượng J-SOX, S2, DC thứ 2, BSHIWAY, không sử dụng template chuẩn phát triển, không đối tượng quản lý xuất khẩu kỹ thuật)
- Đã ghi rõ cố định .NET 10
- Đã ghi rõ không phải thay thế PoC chính thức

## Day 2 DEMO-002 Kịch bản nghiệp vụ mini kế hoạch trung hạn sản phẩm・chuyển trạng thái・định nghĩa phân quyền

Đối tượng:
- `docs/demo/01_demo_scenario.md`
- `docs/demo/state_transition.md`
- `docs/demo/role_matrix.md`
- `docs/demo/screen_list.md`

AC:
- Có luồng đăng ký kế hoạch sản phẩm, phê duyệt, trả lại, xuất biểu mẫu, liên kết kiểu HULFT, batch chốt sổ
- Chuyển trạng thái: `DRAFT`, `SUBMITTED`, `APPROVED`, `REJECTED`, `CANCELLED`, `CLOSED`
- Vai trò: người phụ trách kế hoạch sản phẩm, người phê duyệt, quản trị viên, người vận hành, người phụ trách kiểm toán
- Danh sách màn hình có nhánh rẽ phương thức UI

## Day 3 DEMO-003 Thiết kế DB・môi trường thực thi SQL Server・Golden Master

Đối tượng:
- `docs/demo/table_design.md`
- `docs/demo/sqlserver_environment.md`
- `migration-and-comparison/golden-master/golden_master_policy.md`
- `migration-and-comparison/table_mapping.md`

AC:
- Có lựa chọn SQL Server Docker / LocalDB / SQL Server dùng chung
- Có góc nhìn tương thích SQL Server 2019, thứ tự sắp xếp (collation), nvarchar, decimal, date/datetime2, NULL, ORDER BY, giao dịch
- Đối tượng Golden Master được chia thành màn hình, DB, biểu mẫu, file kiểu HULFT, batch, log

## Day 4 DEMO-004 Thiết kế cấu trúc Legacy .NET Demo

Đối tượng:
- `legacy-net-demo/`
- `docs/demo/02_legacy_structure.md`

AC:
- Đã ghi rõ Legacy .NET Demo là tài sản giả lập không bắt buộc phải compile
- Trình bày như tài liệu học tập về vấn đề tự nhiên phát sinh trong vận hành dài hạn, không phủ nhận tài sản hiện hành
- Sắp xếp phụ thuộc TERASOLUNA.NET, VB.NET, xác thực Form, ExcelCreator, HULFT, phân tán vị trí SQL

## Day 5 DEMO-005 Triển khai giả lập Legacy .NET Demo

Đối tượng:
- `legacy-net-demo/src/`
- `legacy-net-demo/sql/`
- `legacy-net-demo/docs/`

AC:
- Có mã nguồn VB.NET giả lập
- Không chứa DLL TERASOLUNA.NET thực tế hay tài sản thực tế của khách hàng
- Đã ghi rõ tiền đề không thực thi trong `legacy-net-demo/docs/legacy_limitations.md`

## Day 6 DEMO-006 Tạo nền tảng solution Modernized .NET 10

Đối tượng:
- `modernized-net10-demo/`
- `global.json`
- `docs/demo/03_modernized_structure.md`

AC:
- Có phương án cấu trúc project tạo bằng `dotnet new`
- Đã ghi rõ phương châm .NET 10 SDK
- Ứng viên NuGet nhất quán với `templates/nuget_packages.md`
- `dotnet build` thành công đối với đối tượng thực thi

## Day 7 DEMO-007 Kết nối SQL Server・nền tảng EF Core/Dapper

Đối tượng:
- `docker/`
- `modernized-net10-demo/src/ProductPlan.Infrastructure/`
- `docs/demo/db_access_policy.md`

AC:
- Có điều kiện lựa chọn Docker / LocalDB / DB dùng chung
- Có phân chia sử dụng EF Core và Dapper
- Không đưa thông tin bí mật thực tế vào appsettings
- SQL của Dapper được đóng kín trong tầng Repository

## Day 8 DEMO-008 Triển khai màn hình chính・Application Service・Repository

AC:
- Có đường đại diện cho danh sách kế hoạch sản phẩm, đăng ký, chi tiết, phê duyệt/trả lại
- Controller mỏng, đưa logic nghiệp vụ về Application Service
- Repository đảm nhận truy cập DB
- Có test xUnit

## Day 9 DEMO-009 Luận điểm di trú xác thực Form

AC:
- Có luận điểm phụ thuộc xác thực Form hiện hành, Cookie, Session, kiểu ViewState, liên kết BSHIWAY/TC/GDC
- Đã sắp xếp ứng viên chuyển sang Cookie/OIDC/xác thực bên ngoài của ASP.NET Core
- Có góc nhìn CSRF, SameSite, Cookie Secure/HttpOnly

## Day 10 DEMO-010 Kiểm tra dữ liệu nhập・ngoại lệ・log・log kiểm toán

AC:
- Có phương châm kiểm tra dữ liệu nhập bằng FluentValidation hoặc tương đương
- Có log có cấu trúc Serilog và traceId/correlationId
- Log kiểm toán ghi lại ai, khi nào, cái gì, kết quả, đối tượng, lý do

## Day 11 DEMO-011 Sắp xếp tài sản SQL

AC:
- Có phân loại vị trí giả định 105 file SQL
- Phân loại thành viết trực tiếp VB.NET, SQL bên ngoài, cấu hình hệ TERASOLUNA.NET/iBATIS.NET, NHibernate, stored, View, SQL biểu mẫu, SQL liên kết, SQL batch
- Có góc nhìn review SQL Injection, ORDER BY, NULL, ngày tháng, decimal, hiệu năng

## Day 12 DEMO-012 Phương châm chuyển đổi VB.NET→C#

AC:
- Có so sánh C# hóa toàn diện / C# hóa theo giai đoạn / một phần VB.NET tiếp tục
- Không lấy tiền đề chuyển đổi hàng loạt một lần đối với quy mô 1,62 triệu Step hiện hành
- Có review của con người, test, log áp dụng/không áp dụng đối với chuyển đổi AI

## Day 13 DEMO-013 Kiểm kê ExcelCreator 2016・so sánh biểu mẫu

Đối tượng:
- `migration-and-comparison/report-comparison/excelcreator_inventory.md`
- `migration-and-comparison/report-comparison/report_template_mapping.md`
- `migration-and-comparison/report-comparison/report_comparison_matrix.md`

AC:
- Có góc nhìn xác nhận DLL/API/template/giấy phép/thực thi server/có cần Office hay không
- ExcelCreator 12... là ứng viên kế tiếp, không phải tiền đề áp dụng trực tiếp
- So sánh giá trị, vị trí ô, định dạng, phạm vi in, ngắt trang, xuất PDF

## Day 14 DEMO-014 Liên kết kiểu HULFT-HUB/HULFT8

AC:
- Phạm vi xử lý trong demo và phạm vi xử lý trong PoC chính thức được phân chia trong bảng
- Có gửi, nhận, lịch sử, gửi lại, chống gửi trùng, đường HUB, phân định trách nhiệm, chuyển đổi
- Không bao gồm thông tin quản lý HULFT thực tế

## Day 15 DEMO-015 Worker Service・batch chốt sổ・lịch sử job

AC:
- Triển khai giả lập batch chốt sổ bằng Worker Service hoặc console
- Xử lý tính bất biến (idempotency), chạy lại, thất bại giữa chừng, lịch sử job, khóa

## Day 16 DEMO-016 Lập bản đồ tài sản hiện hành・khả năng truy vết

AC:
- Có bảng đối ứng màn hình, VB.NET, phụ thuộc TERASOLUNA.NET, SQL, biểu mẫu, HULFT, batch, test
- Có thể theo dõi yêu cầu→thiết kế→code→test→review

## Day 17 DEMO-017 So sánh cũ-mới・phân loại khác biệt

AC:
- Có so sánh Golden Master
- Phân loại khác biệt: lỗi, khác biệt đặc tả, khác biệt được phép, cần xác nhận, lỗi hiện hành, khác biệt dữ liệu, khác biệt môi trường
- Có góc nhìn so sánh biểu mẫu・file kiểu HULFT・DB・màn hình・batch

## Day 18 DEMO-018 Vận hành review OpenAI・sửa đổi Claude・Human Review

AC:
- Có thể thực thi `prepare_review_inputs`
- JSON review OpenAI được lưu lại
- Phán đoán áp dụng/không áp dụng của con người được lưu vào `human-review.md`

## Day 19 DEMO-019 Kịch bản demo・kết nối PoC

AC:
- Ghi rõ cho khách hàng rằng đây không phải tái hiện đặc tả thực tế F-GDC
- Rõ ràng luận điểm cần xác nhận bằng tài sản thực tế ở PoC chính thức
- Có kịch bản phiên bản 5~10 phút, phiên bản 30 phút, phiên bản kỹ thuật nội bộ

## Day 20 DEMO-020 Review cuối cùng・tạo lại ZIP・checksum

AC:
- `validate_runbook_package.py` hoặc kiểm chứng tương đương vượt qua
- Không còn sót lại ngữ cảnh di trú Java/Spring/Oracle một cách không phù hợp
- ZIP và SHA256 đã được tạo
- Có danh sách sản phẩm bàn giao và phán định cuối cùng
