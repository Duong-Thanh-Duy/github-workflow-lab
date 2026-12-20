# Chuẩn hóa dấu xuống dòng

Đổi CRLF và CR đơn thành LF, sau đó xuất theo LF hoặc CRLF được chỉ định. Giữ nguyên số dòng trống và trạng thái newline cuối.

O(n) thời gian và bộ nhớ; không chuẩn hóa các dấu phân cách Unicode khác.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_line_endings -v
```
