# Phân tích và thiết kế: công thức khuyến mãi Haravan

## 1. Input / Output

| Chức năng           | Dữ liệu nhập (kiểu)                          | Kết quả in ra khi hợp lệ              | Thông báo trong các bẫy                                                           |
| --------------------- | ------------------------------------------------ | ----------------------------------------- | ------------------------------------------------------------------------------------- |
| Xem giá              | không                                           | Mã, tên, giá gốc, giá khuyến mãi   | Lỗi công thức hiện tại                                                           |
| `Đổi công thức` | text : str                                       | Thông báo đã áp dụng công thức    | Biểu thức không hợp lệ; Không chia được cho 0; Giá sau khuyến mãi bị âm |
| Thử công thức      | công thức : str, giá : int, giải pháp : int | Giá sau khuyến mãi                     | Công thức sai, giá không hợp lệ, lựa chọn giải pháp sai                     |
| Benchmark             | sizes : tuple                                    | Bảng thời gian chạy 2 giải pháp (ms) | Không                                                                                |
| Thoát                | không                                           | Thông báo thoát chương trình        | Không                                                                                |

## 2. Luồng chương trình



1. Khởi tạo đối tượng Shop, gồm 3 sản phẩm và công thức ban đầu gia.
2. Hiển thị menu chính, nhận lựa chọn từ người dùng.
3. Xử lý chức năng tương ứng:
   - Chọn 1: Tính và hiển thị giá khuyến mãi.
   - Chọn 2: Nhập công thức, kiểm tra tất cả sản phẩm, hợp lệ mới cập nhật.
   - Chọn 3: Nhập công thức, giá gốc và chọn giải pháp tính.
   - Chọn 4: Đo thời gian chạy eval_v1 và eval_v2.
   - Chọn 5: Kết thúc chương trình.
4. Nếu nhập sai hoặc xảy ra lỗi, hiển thị thông báo lỗi.
5. Quay lại menu chính nếu chưa thoát.

## 3. Hai giải pháp

### Giải pháp 1

- Sử dụng danh sách (list) để lưu các token.
- Duyệt tìm toán tử đầu tiên trong danh sách.
- Lấy hai toán hạng đứng trước toán tử để tính toán.
- Thay ba phần tử bằng kết quả vừa tính.
- Lặp lại đến khi danh sách còn đúng một kết quả.
  Độ phức tạp thời gian: O(n²) do phải tìm toán tử và tạo danh sách mới nhiều lần.

### Giải pháp 2

- Sử dụng Stack (ngăn xếp) để lưu toán hạng.
- Duyệt danh sách token đúng một lần.
- Gặp số thì append() vào Stack.
- Gặp toán tử thì pop() hai toán hạng, thực hiện phép tính rồi đưa kết quả trở lại Stack.
- Kết thúc, Stack phải có đúng một phần tử.
  Độ phức tạp thời gian: O(n) vì mỗi token chỉ được xử lý một lần.

## 4. So sánh

| Tiêu chí                 | Giải pháp 1                          | Giải pháp 2              |
| -------------------------- | -------------------------------------- | -------------------------- |
| Tốc độ (Big-O, số đo) | O(n²), chậm hơn                     | O(n), nhanh hơn           |
| Bộ nhớ phụ              | O(n), tạo danh sách mới nhiều lần | O(n), dùng Stack          |
| Độ dễ đọc             | Dễ hiểu cách rút gọn              | Dễ hiểu khi nắm Stack   |
| Dễ bảo trì              | Khó tối ưu khi công thức dài     | Dễ mở rộng, chỉnh sửa |
| Phù hợp công thức dài | Không phù hợp                       | Phù hợp                  |

Phiên bản Python, máy đo:

| n     | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ----- | ------------------ | ------------------ |
| 1.000 | 6.3                | 0.4                |
| 2.000 | 23.1               | 0.8                |
| 4.000 | 90.8               | 1.4                |

Lựa chọn và lý do:Chọn **giải pháp 2 (**`<span>eval_v2</span>`**)** để áp dụng trong chương trình chính vì có độ phức tạp O(n), tốc độ xử lý nhanh, phù hợp với công thức khuyến mãi dài. Giải pháp 1 được giữ lại để so sánh và đánh giá hiệu quả tối ưu bằng Stack.
