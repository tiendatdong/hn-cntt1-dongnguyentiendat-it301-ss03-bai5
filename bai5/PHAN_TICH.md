# PHÂN TÍCH VIETTEL TOWER ACCESS LOG CLI

## 1. Phân tích Input/Output

### Chức năng 1: Xem các lượt quẹt gần nhất

Input:

- Danh sách nhật ký.
- Số lượt k cần xem.

Output:

- In k lượt mới nhất trước.
- Mỗi lượt gồm giờ quẹt và mã thẻ.

Trường hợp đặc biệt:

- k không phải số nguyên dương: thông báo lỗi.
- k lớn hơn tổng số lượt: in toàn bộ nhật ký theo thứ tự mới nhất trước.
- Nhật ký rỗng: thông báo nhật ký trống.

### Chức năng 2: Ghi lượt quẹt mới

Input:

- Mã thẻ.
- Giờ quẹt theo định dạng HH:MM.

Output:

- Thêm lượt quẹt vào cuối nhật ký.

Trường hợp lỗi:

- Mã thẻ không đúng định dạng VT và 4 chữ số.
- Giờ không đúng định dạng HH:MM.
- Giờ vượt quá 23:59.
- Giờ mới sớm hơn giờ của lượt cuối.

Nếu dữ liệu sai, nhật ký không thay đổi.

Nếu giờ mới bằng giờ lượt cuối thì vẫn được chấp nhận.

### Chức năng 3: Tra cứu

Lựa chọn 1: Đếm lượt theo mã thẻ.

Input:

- Mã thẻ cần tìm.

Output:

- Tổng số lượt quẹt của mã thẻ đó.

Lỗi:

- Mã thẻ không đúng định dạng.

Lựa chọn 2: Tìm giờ đông nhất.

Input:

- Danh sách nhật ký.

Output:

- Khung giờ có nhiều lượt quẹt nhất.
- Số lượt quẹt trong khung giờ.

Nếu nhiều giờ có số lượt bằng nhau, chọn giờ sớm hơn.

### Chức năng 4: Đo hiệu năng

Input:

- Các kích thước nhật ký 20.000, 40.000 và 80.000 lượt.

Output:

- Thời gian đếm lượt một thẻ.
- Thời gian tìm giờ đông nhất.
- Tỉ lệ thời gian giữa hai kích thước liên tiếp.

Sử dụng thư viện timeit để đo thời gian thực thi.

### Chức năng 5: Thoát

Output:

- Đã lưu nhật ký. Tạm biệt!

## 2. Luồng chương trình

1. Khởi tạo nhật ký bằng make_logs().
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng.
4. Thực hiện chức năng tương ứng.
5. Kiểm tra dữ liệu trước khi thay đổi nhật ký.
6. Nếu dữ liệu sai, thông báo lỗi và quay lại menu.
7. Nếu chọn 5, kết thúc chương trình.

## 3. Phân tích độ phức tạp Big-O

Gọi:

- n là tổng số lượt quẹt.
- k là số lượt cần xem.

| Thao tác            | Thời gian | Bộ nhớ phụ |
| ------------------- | --------- | ---------- |
| Xem k lượt gần nhất | O(k)      | O(k)       |
| Ghi lượt mới        | O(1)      | O(1)       |
| Đếm lượt theo thẻ   | O(n)      | O(1)       |
| Tìm giờ đông nhất   | O(n)      | O(1)       |

### Giải thích

Xem k lượt:

- Lấy k phần tử cuối danh sách.
- Đảo ngược để hiển thị lượt mới nhất trước.
- Thời gian và bộ nhớ phụ O(k).

Ghi lượt:

- Kiểm tra mã thẻ và giờ.
- So sánh với lượt cuối.
- Thêm phần tử vào cuối danh sách.
- Thời gian O(1) trung bình.

Đếm lượt:

- Duyệt toàn bộ nhật ký.
- So sánh mã thẻ từng lượt.
- Bộ nhớ phụ O(1).

Tìm giờ đông nhất:

- Tạo mảng 24 phần tử tương ứng 24 giờ.
- Duyệt nhật ký và tăng số lượt theo giờ.
- Tìm giờ có số lượt lớn nhất.
- Bộ nhớ phụ luôn là O(1), không phụ thuộc n.

## 4. Phân tích thuật toán tìm giờ đông nhất

Không sử dụng dictionary có kích thước tăng theo số lượt.

Sử dụng mảng gồm 24 phần tử:

hour_counts = [0] \* 24

Với mỗi lượt:

- Tính giờ bằng phút chia nguyên cho 60.
- Tăng bộ đếm của giờ tương ứng.

Sau đó duyệt 24 phần tử để tìm giờ có số lượt lớn nhất.

Sử dụng phép so sánh lớn hơn thay vì lớn hơn hoặc bằng để khi bằng nhau, giờ sớm hơn được giữ lại.

Độ phức tạp:

- Thời gian: O(n + 24) = O(n).
- Bộ nhớ phụ: O(1).

## 5. Đo hiệu năng

Chương trình sử dụng timeit để đo trung bình 5 lần chạy cho mỗi thao tác.

Các kích thước:

- 20.000 lượt.
- 40.000 lượt.
- 80.000 lượt.

Bảng kết quả được tạo trực tiếp khi chạy chương trình bằng Python.

| Số lượt | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
| ------- | --------------------- | ------------------ |
| 20.000  | Theo kết quả chạy     | Theo kết quả chạy  |
| 40.000  | Theo kết quả chạy     | Theo kết quả chạy  |
| 80.000  | Theo kết quả chạy     | Theo kết quả chạy  |

Phiên bản Python được in khi chạy chức năng benchmark.

### Nhận xét

Cả hai thuật toán đếm lượt và tìm giờ đông nhất đều có độ phức tạp O(n).

Khi n tăng gấp đôi, thời gian thực thi dự kiến tăng khoảng 2 lần.

Tuy nhiên, kết quả thực tế có thể chênh lệch do:

- CPU và bộ nhớ của máy.
- Tiến trình khác đang chạy.
- Bộ nhớ đệm.
- Sai số đo thời gian.
- Chi phí khởi tạo và gọi hàm.

Không nên kết luận độ phức tạp chỉ từ một lần đo. Cần đo nhiều lần, so sánh nhiều kích thước dữ liệu và quan sát xu hướng.

## 6. Kết luận

Chương trình đáp ứng các yêu cầu:

- Xem các lượt quẹt gần nhất.
- Ghi lượt quẹt mới.
- Kiểm tra định dạng mã thẻ và giờ.
- Đảm bảo nhật ký luôn theo thứ tự thời gian.
- Đếm lượt theo mã thẻ.
- Tìm giờ đông nhất bằng bộ nhớ phụ O(1).
- Đo hiệu năng bằng timeit.
