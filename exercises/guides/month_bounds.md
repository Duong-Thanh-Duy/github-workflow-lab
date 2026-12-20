# Hai đầu tháng lịch

Nhận ngày YYYY-MM-DD, trả (ngày đầu tháng, ngày cuối tháng) dạng chuỗi ISO. Dùng calendar.monthrange để xử lý tháng ngắn và năm nhuận.

O(1) thời gian và bộ nhớ trong miền năm 1–9999.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_month_bounds -v
```
