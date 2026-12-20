# Ngày đầu tuần tùy chọn

Nhận ngày ISO và weekday đầu tuần, 0=thứ Hai đến 6=Chủ nhật. Trả ngày đầu tuần chứa ngày đó. Nếu kết quả nằm ngoài miền datetime.date thì gây ValueError.

O(1) thời gian và bộ nhớ; phép tính ngày lịch, không xử lý timestamp.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_week_start -v
```
