# Script thuyết trình 5 phút – Quản lý & tìm kiếm học phần nâng cao

## 0:00 – 0:30 | Mở đầu
Chào thầy/cô và các bạn, em xin trình bày bài tập web **Quản lý và tìm kiếm thông tin các học phần nâng cao**.
Mục tiêu hệ thống là quản lý học phần theo hướng đầy đủ nghiệp vụ: dữ liệu học phần, chương trình đào tạo, đề cương chi tiết, tìm kiếm đa điều kiện, phân quyền người dùng và thống kê trực quan.

---

## 0:30 – 1:10 | Công nghệ và kiến trúc
Hệ thống được xây bằng **Python Django**.
- Backend: Django + ORM
- CSDL: SQLite
- Frontend: Django Template + CSS
- Dashboard chart: Chart.js
- Xuất file: ReportLab PDF

Kiến trúc chia module rõ ràng:
- `courses`: học phần, tìm kiếm, chi tiết, in/PDF, dashboard
- `programs`: chương trình đào tạo
- `syllabus`: các bảng đề cương nâng cao
- `search`: route hỗ trợ tìm kiếm

---

## 1:10 – 2:00 | Demo vai trò và phân quyền
Em đăng nhập bằng tài khoản demo:
- Admin: quản trị đầy đủ
- Giảng viên: xem dashboard, xuất/in học phần
- Sinh viên: chỉ xem thông tin học phần

Điểm kiểm soát quyền:
1. Chỉ **Admin** truy cập được `/admin/`
2. Chỉ **Admin/Giảng viên** được in và xuất PDF
3. Sinh viên không thấy nút in/PDF trên giao diện
4. Dashboard chỉ mở cho Admin/Giảng viên

=> Quyền được khóa ở cả backend và UI.

---

## 2:00 – 3:00 | Demo chức năng tìm kiếm và quản lý học phần
Tại trang danh sách học phần:
- Tìm kiếm full-text theo mã, tên, bộ môn, mô tả
- Lọc theo chương trình, loại học phần, trạng thái mở môn
- Lọc theo khoảng tín chỉ và học kỳ
- Sắp xếp theo mã, tên, tín chỉ giảm dần, cập nhật mới
- Có phân trang để xử lý dữ liệu lớn

Khi vào chi tiết học phần:
- Thông tin tổng quan học phần
- Các tab đề cương nâng cao:
  - Course Goals
  - Learning Outcomes
  - Assessment
  - Teaching Plan (sắp theo tuần)
  - Tài liệu và quy định

---

## 3:00 – 4:00 | Demo chương trình đào tạo và dashboard
Phần chương trình đào tạo:
- Mỗi chương trình liên kết nhiều học phần
- Quản lý học kỳ, thứ tự môn trong CTĐT, bắt buộc/tự chọn

Phần dashboard:
- KPI: tổng học phần, đang mở, tổng chương trình, tỷ lệ bắt buộc/tự chọn
- Bảng phân bổ theo bộ môn
- Top học phần xuất hiện nhiều trong các chương trình
- Biểu đồ cột + doughnut để trực quan dữ liệu

---

## 4:00 – 4:40 | Điểm mạnh logic hệ thống
- Logic chia tầng rõ: model – view – template
- Filter/search tách tham số rõ ràng, dễ mở rộng
- Dữ liệu hỗ trợ song ngữ VI/EN
- Luồng quyền người dùng an toàn: middleware + decorator + ẩn nút UI
- Có script seed dữ liệu và role để demo nhanh, tái lập dễ dàng

---

## 4:40 – 5:00 | Kết luận
Tóm lại, hệ thống đã đáp ứng các nhóm yêu cầu chính:
1. Quản lý học phần nâng cao đầy đủ
2. Tìm kiếm và lọc linh hoạt
3. Quản lý đề cương theo cấu trúc rõ ràng
4. Phân quyền đúng vai trò
5. Dashboard trực quan, hỗ trợ theo dõi dữ liệu

Em xin hết, cảm ơn thầy/cô và các bạn.

---

## Phần hỏi nhanh (Q&A gợi ý)
**Q1: Nếu đổi DB sang PostgreSQL thì sao?**
A: Chỉ cần cập nhật cấu hình `DATABASES` trong Django, model hiện tại giữ nguyên.

**Q2: Sinh viên có thể lách URL để lấy PDF không?**
A: Không. Endpoint PDF/In có decorator kiểm tra role ở backend.

**Q3: Dữ liệu demo khởi tạo thế nào?**
A: Dùng `python manage.py seed_demo` và `python manage.py setup_roles`.
