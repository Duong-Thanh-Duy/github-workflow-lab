# Đọc ngày ISO và tuần ISO

Chỉ nhận đúng YYYY-MM-DD. Trả (năm,tháng,ngày,weekday,năm-tuần-ISO,số-tuần-ISO), weekday 0=thứ Hai. Năm của tuần ISO có thể khác năm lịch.

O(1) thời gian và bộ nhớ trong miền năm 1–9999.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_iso_date_info -v
```
