# Quản lý & tìm kiếm thông tin Học phần nâng cao (Django)

## 1) Giới thiệu
Đây là web bài tập quản lý học phần nâng cao, gồm:
- Quản lý danh sách học phần và thông tin song ngữ (VI/EN)
- Quản lý chương trình đào tạo và liên kết học phần theo học kỳ
- Quản lý đề cương nâng cao (Course Goals, Learning Outcomes, Assessment, Teaching Plan, tài liệu, quy định)
- Tìm kiếm full-text + lọc đa điều kiện
- Dashboard thống kê + biểu đồ trực quan
- In học phần và xuất PDF theo quyền

---

## 2) Công nghệ sử dụng
- Python 3.14 + Django 5.2
- SQLite (mặc định)
- HTML/CSS + Django Template
- Chart.js (CDN) cho biểu đồ dashboard
- ReportLab để xuất PDF

---

## 3) Cấu trúc chức năng chính
- `courses/`: học phần, danh sách/tìm kiếm, chi tiết, in/PDF, dashboard
- `programs/`: chương trình đào tạo, chi tiết học phần theo chương trình
- `syllabus/`: các bảng đề cương nâng cao
- `search/`: route hỗ trợ tìm kiếm
- `templates/`: giao diện
- `static/css/`: style giao diện và in ấn

---

## 4) Hướng dẫn chạy dự án
### Bước 1: Kích hoạt môi trường ảo
```bash
source .venv/bin/activate
```

### Bước 2: Cài thư viện (nếu cần)
```bash
pip install "django>=5.1,<6.0" "reportlab>=4.2,<5.0"
```

### Bước 3: Chạy migration
```bash
python manage.py makemigrations
python manage.py migrate
```

### Bước 4: Tạo dữ liệu demo
```bash
python manage.py seed_demo
python manage.py setup_roles
```

### Bước 5: Chạy server
```bash
python manage.py runserver
```
Mở trình duyệt tại: `http://127.0.0.1:8000/`

---

## 5) Tài khoản demo & phân quyền
Sau khi chạy `setup_roles`:
- Admin: `admin_demo / Admin@12345`
- Giảng viên: `giangvien_demo / Teacher@12345`
- Sinh viên: `sinhvien_demo / Student@12345`

### Quyền truy cập
- **Admin**:
  - Truy cập `/admin/`
  - Xem dashboard
  - In học phần + xuất PDF
  - Quản trị toàn bộ dữ liệu
- **Giảng viên**:
  - Xem dashboard
  - In học phần + xuất PDF
  - Không vào `/admin/`
- **Sinh viên**:
  - Xem danh sách/chi tiết học phần
  - Không thấy nút in/PDF
  - Không vào dashboard và `/admin/`

---

## 6) Danh sách URL chính
- `/` : Danh sách học phần + tìm kiếm + lọc + phân trang
- `/courses/<id>/` : Chi tiết học phần theo tab
- `/courses/<id>/print/` : In học phần (theo quyền)
- `/courses/<id>/pdf/` : Xuất PDF (theo quyền)
- `/programs/` : Danh sách chương trình đào tạo
- `/programs/<id>/` : Chi tiết chương trình + học phần liên kết
- `/dashboard/` : Dashboard thống kê + biểu đồ (Admin/Giảng viên)
- `/accounts/login/` : Đăng nhập
- `/admin/` : Trang quản trị (chỉ Admin)

---

## 7) Logic nghiệp vụ chính
### 7.1 Tìm kiếm và lọc học phần
Tại trang danh sách `/`, hệ thống hỗ trợ:
- Full-text theo mã, tên, bộ môn, mô tả
- Lọc theo chương trình, loại học phần, trạng thái
- Lọc theo khoảng tín chỉ (`credits_min`, `credits_max`)
- Lọc theo học kỳ
- Sắp xếp theo mã, tên, tín chỉ giảm dần, cập nhật mới nhất
- Phân trang để hiển thị gọn dữ liệu lớn

### 7.2 Quản lý chương trình đào tạo
- Mỗi chương trình có nhiều học phần thông qua bảng liên kết `ProgramCourse`
- Với mỗi liên kết có: học kỳ, thứ tự trong CTĐT, bắt buộc/tự chọn

### 7.3 Quản lý đề cương nâng cao
Mỗi học phần quản lý các thành phần:
- Course Goals
- Learning Outcomes
- Mapping Goals–Outcomes
- Course Assessment
- Teaching Plan (sắp xếp theo tuần)
- Reference Materials
- Course Policies

Tất cả hỗ trợ trường song ngữ (VI + `_en`) và cờ `is_english`.

### 7.4 Dashboard thống kê
Dashboard hiển thị:
- Tổng học phần, số học phần đang mở
- Tổng chương trình đào tạo
- Tỷ lệ học phần bắt buộc/tự chọn
- Phân bổ học phần theo bộ môn (bảng + biểu đồ cột)
- Top học phần xuất hiện nhiều trong chương trình (bảng)
- Biểu đồ doughnut cho bắt buộc/tự chọn

### 7.5 Kiểm soát quyền
- Middleware chặn `/admin/` nếu không phải superuser
- Decorator chặn endpoint in/PDF nếu user không thuộc `Admin` hoặc `GiangVien`
- UI cũng ẩn nút tương ứng để tránh thao tác nhầm

---

## 8) Luồng demo gợi ý khi bảo vệ bài
1. Đăng nhập `admin_demo` → vào dashboard xem thống kê + biểu đồ.
2. Vào danh sách học phần, thử search + filter + sort + phân trang.
3. Mở chi tiết một học phần, xem các tab đề cương.
4. Thử in hoặc xuất PDF.
5. Đăng nhập `sinhvien_demo`, xác nhận không có quyền dashboard/admin và không thấy nút in/PDF.

---

## 9) Kiểm tra nhanh hệ thống
```bash
python manage.py check
```
Nếu kết quả là `System check identified no issues` thì hệ thống đang ổn.

---

## 10) Ghi chú
- Dự án dùng SQLite để chạy nhanh trong môi trường bài tập.
- Có thể nâng cấp lên PostgreSQL/MySQL bằng cách đổi `DATABASES` trong `settings.py`.
- Dữ liệu demo có thể chạy lại nhiều lần qua `seed_demo` và `setup_roles`.
