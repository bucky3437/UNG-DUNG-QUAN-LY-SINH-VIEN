# GIỚI THIỆU ỨNG DỤNG QUẢN LÝ SINH VIÊN SỬ DỤNG B-TREE BẬC 3

## 1. Mục tiêu

Ứng dụng được xây dựng nhằm minh họa cách sử dụng cấu trúc dữ liệu B-Tree (cụ thể là B-Tree bậc 3) để làm chỉ mục tăng tốc các thao tác tra cứu trên bảng dữ liệu sinh viên.

Yêu cầu chính:
- Quản lý danh sách sinh viên với các thông tin: Mã SV, Họ và Tên, Giới tính, Khoa.
- Thực hiện các thao tác: thêm sinh viên, xóa sinh viên, tìm kiếm sinh viên theo Mã SV hoặc theo Họ tên.
- Sử dụng B-Tree bậc 3 làm chỉ mục theo Mã SV, thể hiện rõ sự thay đổi của bảng gốc và cây chỉ mục sau mỗi thao tác.
- Giao diện web đơn giản, dễ dùng, triển khai được trên GitHub.

## 2. Công nghệ sử dụng

- Ngôn ngữ backend: Python 3 (Flask).
- Cấu trúc dữ liệu: B-Tree bậc 3 tự cài đặt (file `btree.py`).
- Ngôn ngữ frontend: HTML, CSS, JavaScript thuần.
- Giao tiếp client–server: REST API (JSON) thông qua HTTP.
- Thư viện hỗ trợ: `flask`, `flask-cors` (cho phép frontend gọi API qua AJAX).

## 3. Mô hình dữ liệu và B-Tree bậc 3

### 3.1. Dữ liệu sinh viên

Mỗi sinh viên được lưu với các trường:
- **Mã SV**: chuỗi dạng `2x52xxxx` (x là các chữ số ngẫu nhiên) – được dùng làm khóa chính.
- **Họ và Tên**.
- **Giới tính**: Nam / Nữ.
- **Khoa**: một trong các giá trị: KHMT, TTNT, ATTT, KTPM, PMCL, KHCL, KHBC.

Dữ liệu gốc được lưu trong một danh sách `students` trên backend. Khi khởi động hệ thống, chương trình tự sinh ngẫu nhiên 10 sinh viên mẫu để minh họa.

### 3.2. Chỉ mục B-Tree bậc 3

- B-Tree bậc 3 có bậc tối thiểu `t = 3`:
  - Mỗi node (trừ root) chứa từ `t-1 = 2` đến `2t-1 = 5` khóa.
  - Số con của một node nằm trong khoảng từ `t = 3` đến `2t = 6`.
- Cây được dùng làm chỉ mục theo **Mã SV**:
  - Mỗi khóa trong B-Tree là một Mã SV.
  - Mỗi giá trị đi kèm là toàn bộ object sinh viên tương ứng.
- Các thao tác hỗ trợ:
  - **insert(k, value)**: chèn sinh viên mới vào cây, thực hiện tách node khi cần.
  - **search(k)**: tìm sinh viên theo Mã SV với độ phức tạp O(log n).
  - **traverse()**: duyệt cây trung thứ tự, trả về danh sách (Mã SV, sinh viên) đã được sắp xếp tăng dần.
  - **delete(k)**: trong phiên bản minh họa hiện tại, thao tác xóa được cài đặt bằng cách dựng lại B-Tree từ danh sách `students` sau khi xóa trên bảng gốc. Cách làm này đơn giản, dễ quan sát cho mục đích học thuật.

## 4. Kiến trúc hệ thống

### 4.1. Backend (Flask)

Các thành phần chính:
- **`btree.py`**: cài đặt lớp `BTreeNode` và `BTree` (bậc 3).
- **`app.py`**:
  - Khởi tạo danh sách sinh viên `students` và cây chỉ mục `btree`.
  - Sinh 10 sinh viên mẫu ngay khi khởi động.
  - Định nghĩa các API:
    - `GET /students`: trả về danh sách sinh viên.
    - `POST /students`: thêm sinh viên mới, cập nhật cả `students` và `btree`.
    - `DELETE /students/<ma_sv>`: xóa sinh viên khỏi `students` và dựng lại `btree`.
    - `GET /students/search`: tìm sinh viên theo Mã SV (dùng B-Tree) hoặc theo Họ tên (tìm tuyến tính trên `students`).
    - `GET /btree`: trả về toàn bộ B-Tree dưới dạng danh sách sau khi duyệt trung thứ tự.

### 4.2. Frontend (HTML/CSS/JS)

- **`index.html`**:
  - Form thêm sinh viên với các trường: Mã SV, Họ và Tên, Giới tính, Khoa.
  - Khu vực tìm kiếm theo Mã SV hoặc Họ tên.
  - Bảng hiển thị danh sách sinh viên (Mã SV, Họ và Tên, Khoa, Giới tính, nút Xóa).
  - Vùng hiển thị cấu trúc B-Tree (Mã SV, Họ tên, Khoa) để người dùng quan sát chỉ mục.
- **`main.js`**:
  - Gửi request `POST` khi thêm sinh viên, `DELETE` khi xóa, `GET` khi tìm kiếm hoặc tải danh sách.
  - Sau mỗi thao tác, luôn gọi lại `loadStudents()` và `loadBTree()` để cập nhật **bảng gốc** và **cây chỉ mục**.
- **`style.css`**:
  - Thiết kế giao diện đơn giản, hiện đại: khung trắng giữa màn hình, bảng có đường kẻ, vùng B-Tree được tô nền xanh nhạt để dễ phân biệt.

## 5. Minh họa quy trình thao tác

### 5.1. Khởi động hệ thống

- Khi chạy backend (`python app.py`), chương trình tự sinh 10 sinh viên mẫu, đồng thời chèn vào B-Tree theo Mã SV.
- Giao diện web khi mở `frontend/index.html` sẽ hiển thị:
  - Danh sách 10 sinh viên mẫu trong bảng.
  - Cấu trúc B-Tree tương ứng, sắp xếp theo Mã SV.

### 5.2. Thêm sinh viên

1. Người dùng nhập Mã SV, Họ và Tên, Giới tính, Khoa rồi nhấn **"Thêm sinh viên"**.
2. Frontend gửi request `POST /students` lên server.
3. Backend:
   - Thêm sinh viên mới vào danh sách `students`.
   - Gọi `btree.insert(ma_sv, student)` để chèn vào B-Tree.
4. Frontend tải lại danh sách (`GET /students`) và cây (`GET /btree`), hiển thị sinh viên mới ở cả bảng và cây.

### 5.3. Xóa sinh viên

1. Người dùng nhấn nút **"Xóa"** trên dòng sinh viên trong bảng.
2. Frontend gửi `DELETE /students/<ma_sv>`.
3. Backend:
   - Xóa sinh viên khỏi `students`.
   - Khởi tạo lại cây `BTree(t=3)` và chèn lại toàn bộ sinh viên còn lại vào cây.
4. Frontend tải lại dữ liệu, cho thấy sinh viên đã bị xóa khỏi cả bảng gốc lẫn cấu trúc B-Tree.

### 5.4. Tìm kiếm sinh viên

- **Theo Mã SV**:
  - Frontend gửi `GET /students/search?ma_sv=...`.
  - Backend gọi `btree.search(ma_sv)`, trả về kết quả (nhanh, O(log n)).
- **Theo Họ tên**:
  - Frontend gửi `GET /students/search?ho_ten=...`.
  - Backend lọc tuyến tính trên danh sách `students`, phù hợp khi minh họa sự khác biệt giữa tra cứu có chỉ mục và không có chỉ mục.

## 6. Cách cài đặt và chạy

1. Cài đặt Python 3 và pip.
2. Cài các thư viện cần thiết:
   - `pip install flask`
   - `pip install flask-cors`
3. Chạy backend:
   - Mở terminal tại thư mục `backend`.
   - Chạy: `python app.py` (hoặc dùng lệnh tương đương với môi trường Python đang cấu hình).
4. Chạy frontend:
   - Mở file `frontend/index.html` bằng trình duyệt (Chrome, Edge, ...).
   - Thực hiện các thao tác thêm, xóa, tìm kiếm và quan sát cập nhật trên bảng và cây B-Tree.

## 7. Kết luận

Ứng dụng minh họa rõ ràng cách sử dụng B-Tree bậc 3 làm chỉ mục cho dữ liệu sinh viên:
- Khi **thêm** hoặc **xóa** sinh viên, có thể quan sát ngay sự thay đổi trên **bảng gốc** và **cây chỉ mục**.
- Tìm kiếm theo Mã SV được tăng tốc nhờ B-Tree (độ phức tạp O(log n)), trong khi tìm kiếm theo Họ tên vẫn dùng cách tuyến tính để tiện so sánh.

Nhờ giao diện web trực quan và mã nguồn đơn giản, ứng dụng phù hợp cho mục đích học tập, minh họa cấu trúc dữ liệu B-Tree và các kỹ thuật xây dựng chỉ mục trong hệ quản trị cơ sở dữ liệu.
