# Đọc khoảng thời gian có đơn vị

`duration_seconds("1d2h30m5s")` trả `95405` giây. Chấp nhận các phần tùy chọn
theo thứ tự d, h, m, s; mỗi phần dùng 1–6 chữ số ASCII. Có thể bỏ đơn vị giữa
hoặc dùng giá trị lớn như `90m`. `0s` hợp lệ, chuỗi rỗng không hợp lệ.

Không hỗ trợ số âm, thập phân, khoảng trắng hoặc tháng/năm. Một ngày ở đây là
khoảng thời gian 86400 giây, không phải phép tính lịch qua DST. Chi phí O(n).

```powershell
python -m unittest exercises.test_duration_parser -v
```
