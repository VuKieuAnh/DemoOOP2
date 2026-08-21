# ỨNG DỤNG QUẢN LÝ VIỆN PHÍ

## 1. Giới thiệu

Đây là chương trình quản lý phiếu khám và tính viện phí được xây dựng bằng Python, chạy trên Terminal của Visual Studio Code.

Chương trình được xây dựng nhằm vận dụng 4 tính chất của lập trình hướng đối tượng:

* Tính trừu tượng.
* Tính kế thừa.
* Tính đóng gói.
* Tính đa hình.

## 2. Chức năng

Chương trình cung cấp các chức năng:

1. Thêm phiếu khám mới.
2. Nhập thông tin bệnh nhân.
3. Thêm nhiều dịch vụ vào một phiếu khám.
4. Tính tổng chi phí dịch vụ.
5. Tính số tiền bảo hiểm thanh toán.
6. Tính số tiền bệnh nhân phải thanh toán.
7. Hiển thị danh sách hóa đơn viện phí.
8. Thoát chương trình.

## 3. Các loại dịch vụ

### Khám bệnh

* Khám thông thường: chi phí bằng đơn giá.
* Khám cấp cứu: chi phí bằng đơn giá nhân 1,5.
* Bảo hiểm chỉ xét đơn giá ban đầu.
* Phần phụ thu cấp cứu không được bảo hiểm chi trả.

### Xét nghiệm

* Chi phí bằng đơn giá nhân số lượng xét nghiệm.
* Nếu lấy mẫu tại nhà, cộng thêm 50.000 đồng.
* Phí lấy mẫu tại nhà không được bảo hiểm chi trả.

### Điều trị nội trú

* Phòng thường: chi phí bằng đơn giá nhân số ngày.
* Phòng VIP: chi phí bằng đơn giá nhân số ngày và nhân thêm 1,3.
* Bảo hiểm chỉ xét tối đa 500.000 đồng mỗi ngày.
* Phần phụ thu phòng VIP không được bảo hiểm chi trả.

## 4. Công thức tính viện phí

Tiền bảo hiểm thanh toán:

```text
Tiền bảo hiểm
= Chi phí được xét bảo hiểm × Tỷ lệ bảo hiểm / 100
```

Tiền bệnh nhân thanh toán:

```text
Tiền bệnh nhân thanh toán
= Tổng chi phí − Tiền bảo hiểm thanh toán
```

## 5. Cấu trúc dự án

```text
quan_ly_vien_phi/
│
├── main.py
├── dich_vu.py
├── benh_nhan.py
├── phieu_kham.py
└── README.md
```

Chức năng của từng file:

| File            | Nội dung                               |
| --------------- | -------------------------------------- |
| `dich_vu.py`    | Chứa lớp trừu tượng và các lớp dịch vụ |
| `benh_nhan.py`  | Chứa lớp bệnh nhân                     |
| `phieu_kham.py` | Chứa lớp phiếu khám và tính viện phí   |
| `main.py`       | Chứa menu và điều khiển chương trình   |
| `README.md`     | Hướng dẫn sử dụng dự án                |

## 6. Các lớp trong chương trình

### Lớp DichVuYTe

Đây là lớp trừu tượng chứa thông tin chung:

* Mã dịch vụ.
* Tên dịch vụ.
* Đơn giá.

Lớp quy định các phương thức tính chi phí và tính chi phí được bảo hiểm xét thanh toán.

### Lớp KhamBenh

Kế thừa lớp `DichVuYTe` và bổ sung:

* Chuyên khoa.
* Trạng thái cấp cứu.

### Lớp XetNghiem

Kế thừa lớp `DichVuYTe` và bổ sung:

* Số lượng xét nghiệm.
* Trạng thái lấy mẫu tại nhà.

### Lớp DieuTriNoiTru

Kế thừa lớp `DichVuYTe` và bổ sung:

* Số ngày điều trị.
* Loại phòng.

### Lớp BenhNhan

Quản lý:

* Mã bệnh nhân.
* Họ tên.
* Năm sinh.
* Tỷ lệ bảo hiểm.

### Lớp PhieuKham

Quản lý:

* Mã phiếu.
* Ngày khám.
* Bệnh nhân.
* Danh sách dịch vụ đã sử dụng.

Lớp này thực hiện tính tổng viện phí, tiền bảo hiểm và số tiền bệnh nhân phải thanh toán.

## 7. Cách chương trình vận dụng OOP

| Tính chất  | Cách áp dụng                                    |
| ---------- | ----------------------------------------------- |
| Trừu tượng | `DichVuYTe` là lớp trừu tượng                   |
| Kế thừa    | Các lớp dịch vụ kế thừa `DichVuYTe`             |
| Đóng gói   | Đơn giá và tỷ lệ bảo hiểm được đóng gói         |
| Đa hình    | Mỗi loại dịch vụ có cách tính chi phí khác nhau |

Tính đa hình được thể hiện khi chương trình gọi phương thức tính chi phí của từng dịch vụ mà không cần kiểm tra đó là khám bệnh, xét nghiệm hay điều trị nội trú.

## 8. Yêu cầu môi trường

* Python 3.10 trở lên.
* Visual Studio Code.
* Extension Python của Microsoft.

Chương trình không yêu cầu cài đặt thư viện ngoài.

## 9. Cách chạy chương trình

Mở thư mục dự án bằng Visual Studio Code.

Mở Terminal và chạy:

```bash
python main.py
```

Trên macOS hoặc Linux có thể sử dụng:

```bash
python3 main.py
```

## 10. Cách sử dụng

Sau khi chạy, chương trình hiển thị menu:

```text
========================================
QUẢN LÝ VIỆN PHÍ
========================================
1. Thêm phiếu khám
2. Hiển thị các phiếu khám
0. Thoát
```

### Thêm phiếu khám

Chọn chức năng `1`, sau đó nhập lần lượt:

1. Mã phiếu.
2. Ngày khám.
3. Mã bệnh nhân.
4. Họ tên bệnh nhân.
5. Năm sinh.
6. Tỷ lệ bảo hiểm.
7. Số lượng dịch vụ.
8. Thông tin của từng dịch vụ.

### Hiển thị phiếu khám

Chọn chức năng `2` để hiển thị:

* Thông tin bệnh nhân.
* Danh sách dịch vụ.
* Chi phí từng dịch vụ.
* Tổng chi phí.
* Số tiền bảo hiểm thanh toán.
* Số tiền bệnh nhân thanh toán.

### Thoát chương trình

Chọn `0` để kết thúc chương trình.

## 11. Dữ liệu kiểm thử đề xuất

Nên kiểm tra các trường hợp:

* Bệnh nhân không có bảo hiểm.
* Bệnh nhân có bảo hiểm 80%.
* Bệnh nhân có bảo hiểm 95%.
* Khám thông thường.
* Khám cấp cứu.
* Xét nghiệm có lấy mẫu tại nhà.
* Xét nghiệm không lấy mẫu tại nhà.
* Điều trị phòng thường.
* Điều trị phòng VIP.
* Một phiếu khám có nhiều loại dịch vụ.

## 12. Xử lý lỗi

Chương trình cần thông báo khi:

* Đơn giá không phải là số.
* Đơn giá nhỏ hơn hoặc bằng 0.
* Tỷ lệ bảo hiểm nằm ngoài khoảng từ 0 đến 100.
* Số lượng xét nghiệm không hợp lệ.
* Số ngày điều trị không hợp lệ.
* Loại phòng không phải “Thường” hoặc “VIP”.
* Người dùng chọn chức năng không tồn tại.

## 13. Hạn chế

* Dữ liệu hiện chỉ được lưu trong bộ nhớ.
* Khi tắt chương trình, dữ liệu đã nhập sẽ mất.
* Chương trình chưa hỗ trợ sửa hoặc xóa phiếu khám.
* Chương trình chưa lưu dữ liệu vào CSV, JSON hoặc cơ sở dữ liệu.

## 14. Hướng phát triển

Có thể tiếp tục bổ sung:

* Lưu và đọc dữ liệu bằng JSON.
* Xuất hóa đơn ra CSV.
* Tìm kiếm phiếu khám.
* Sửa hoặc xóa phiếu khám.
* Thống kê doanh thu.
* Kết nối cơ sở dữ liệu SQLite.
* Xây dựng giao diện bằng Tkinter hoặc Flask.
