# PHÂN TÍCH – PHÚC LONG SHIFT SALES CLI

## 1. Mục tiêu và cấu trúc dữ liệu

Chương trình quản lý số ly đã bán trong một ca. Thực đơn `menu` là dictionary có dạng:

- Khóa: mã món (ví dụ `TD02`).
- Giá trị: bộ `(tên món, giá tiền)`.

Dictionary `sales` bắt đầu bằng `{}` ở đầu ca:

- Khóa: mã món đã bán, luôn được chuẩn hóa thành chữ in hoa.
- Giá trị: tổng số ly đã bán của mã món đó.

Ví dụ: `{"TD02": 3, "CF03": 2}` nghĩa là đã bán 3 ly trà đào và 2 ly cà phê sữa.

## 2. Phân tích Input/Output từng chức năng

### Chức năng 1 – Xem thực đơn
- Input: lựa chọn menu `1`, không cần dữ liệu bổ sung.
- Output: in từng món theo thứ tự khai báo trong `make_menu()`, gồm mã, tên và giá.
- Trường hợp thường: in đủ 5 món.
- Bẫy dữ liệu: không có dữ liệu người dùng cần chuyển đổi; giá được định dạng dấu chấm phân cách hàng nghìn.

### Chức năng 2 – Bán món
- Input: mã món và số ly.
- Xử lý: bỏ khoảng trắng hai đầu, chuyển mã món thành chữ in hoa; kiểm tra mã tồn tại; chuyển số ly sang số nguyên và kiểm tra trong khoảng 1 đến 20; cộng vào `sales`.
- Output thành công: tên món và tổng số ly của món trong ca.
- Bẫy 1: ` td02 ` được chuẩn hóa thành `TD02`.
- Bẫy 2: `0`, `21`, `-1`, `2.5`, chữ hoặc chuỗi rỗng đều phát sinh `ValueError("Số ly phải từ 1 đến 20")`. Dữ liệu chỉ được cập nhật sau khi mọi kiểm tra hợp lệ nên lỗi không làm đổi `sales`.
- Mã không tồn tại: phát sinh `ValueError("Không có món XX99")` với mã đã chuẩn hóa.
- Mỗi lần bán chỉ truy cập dictionary theo khóa, không duyệt danh sách giao dịch.

### Chức năng 3 – Thống kê ca
- Input: `menu` và `sales` hiện tại.
- Output: một dòng cho mỗi món có số lượng lớn hơn 0, theo thứ tự thực đơn; dòng cuối là tổng doanh thu.
- Doanh thu món = số ly × giá món.
- Bẫy 3: nếu `sales` rỗng, kết quả vẫn có đúng dòng `Tổng doanh thu: 0đ`.

### Chức năng 4 – Món bán chạy nhất
- Input: `menu` và `sales`.
- Output: tên tất cả món có số ly lớn nhất và số ly tương ứng; các món đồng hạng theo thứ tự thực đơn.
- Bẫy 3: nếu ca chưa bán món nào, phát sinh `ValueError("Ca này chưa bán món nào")`.
- Bẫy 4: nếu nhiều món có cùng số ly cao nhất, tất cả đều được trả về, không chỉ lấy món đầu tiên.

### Chức năng 5 – Thoát
- Input: lựa chọn `5`.
- Output: `Đã chốt ca. Tạm biệt!` và kết thúc vòng lặp.

### Lựa chọn menu không hợp lệ
- Input: chuỗi không phải `1` đến `5`, ví dụ `9` hoặc `abc`.
- Output: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi quay lại menu.

## 3. Luồng chương trình (mã giả)

```text
Tạo menu
Tạo sales = {}

Lặp vô hạn:
    In menu chính
    Đọc lựa chọn

    Nếu lựa chọn = 1:
        In các món trong menu
    Nếu lựa chọn = 2:
        Đọc mã món và số ly
        Gọi sell()
        Nếu hợp lệ: in kết quả
        Nếu lỗi: in "Lỗi: ..." và tiếp tục vòng lặp
    Nếu lựa chọn = 3:
        Gọi shift_report() và in từng dòng
    Nếu lựa chọn = 4:
        Gọi best_sellers()
        Nếu chưa bán: in thông báo lỗi
        Ngược lại: in tất cả món bán chạy nhất
    Nếu lựa chọn = 5:
        In lời chào và thoát vòng lặp
    Ngược lại:
        In thông báo lựa chọn không hợp lệ
```

## 4. Chạy tay dictionary `sales`

Ban đầu: `sales = {}`.

Theo kịch bản mẫu và các lượt bán hợp lệ:

| Lần bán | Dữ liệu nhập | Chuẩn hóa / kết quả | `sales` sau lần bán |
|---|---|---|---|
| 1 | `td02`, `3` | `TD02`, bán 3 ly Trà đào | `{"TD02": 3}` |
| 2 | `XX99`, `1` | Mã không tồn tại, báo lỗi | `{"TD02": 3}` |
| 3 | `CF03`, `3` | Bán 3 ly Cà phê sữa | `{"TD02": 3, "CF03": 3}` |
| 4 | `TD02`, `1` | Bán thêm 1 ly Trà đào | `{"TD02": 4, "CF03": 3}` |

Lượt nhập `XX99` không thay đổi dictionary vì kiểm tra mã được thực hiện trước khi cập nhật. Tương tự, số ly không hợp lệ cũng không làm thay đổi dữ liệu.

Ở kịch bản kiểm tra tự động, thống kê cuối ca:
- Trà đào: 4 ly × 50.000đ = 200.000đ.
- Cà phê sữa: 3 ly × 45.000đ = 135.000đ.
- Tổng doanh thu: 335.000đ.
- Món bán chạy nhất: Trà đào (4 ly).

## 5. So sánh cách lưu list và đếm bằng dict

Ký hiệu:
- `n`: số lần bán trong ca.
- `m`: số món trong thực đơn (ở bài này `m = 5`).

| Công việc | Cách cũ: lưu list giao dịch | Cách mới: dict đếm ngay |
|---|---:|---:|
| Ghi một lần bán | `O(1)` để append | `O(1)` trung bình để tra cứu/cập nhật khóa |
| Dung lượng lưu giao dịch | `O(n)` | `O(m)` tối đa theo số mã món |
| Thống kê cuối ca | Có thể `O(n × m)` nếu duyệt từng món rồi quét toàn bộ list | `O(m)` để duyệt thực đơn và lấy số lượng |
| Chuẩn hóa mã | Phải xử lý từng giao dịch khi đếm | Chuẩn hóa ngay trước khi cập nhật |

Với dict, mỗi lần bán cập nhật trực tiếp bằng `sales[code] = sales.get(code, 0) + quantity`, trung bình `O(1)`. Cuối ca chỉ cần duyệt thực đơn để tính doanh thu, `O(m)`. Không cần lưu lại từng giao dịch nên bộ nhớ phụ cho thống kê chỉ phụ thuộc số mã món.

Lưu ý: tra cứu dictionary có độ phức tạp trung bình `O(1)`; trường hợp xấu lý thuyết có thể cao hơn do va chạm băm. Bài kiểm tra tốc độ 100.000 lần bán xác nhận cách triển khai không quét lại danh sách giao dịch trong mỗi lần bán.
