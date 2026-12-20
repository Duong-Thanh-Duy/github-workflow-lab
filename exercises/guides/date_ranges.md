# Khoảng ngày lịch

`inclusive_dates(date(2024, 2, 28), date(2024, 3, 1))` bao gồm cả ngày nhuận
29/2 và hai đầu mút. Cần `datetime.date`, không nhận `datetime.datetime` để
tránh trộn múi giờ và giờ trong ngày. Khoảng đảo ngược bị từ chối.

Giới hạn mặc định 3660 ngày để tránh cấp phát nhầm khoảng quá lớn. Tính theo
ngày lịch, không đổi thành timestamp hoặc giả định một ngày luôn có 86400 giây.
Chi phí O(số ngày) thời gian và bộ nhớ.

```powershell
python -m unittest exercises.test_date_ranges -v
```
