# Lịch thử lại có giới hạn

`retry_delays(6, initial=2, cap=10)` trả `[2, 4, 8, 10, 10, 10]` giây.
`attempts` là số lần chờ thử lại, không bao gồm lần gọi dịch vụ đầu tiên.
Tối đa 10000 lần, khoảng chờ không âm, hệ số ít nhất 1; không nhận NaN/Infinity.
Hàm chỉ tính lịch chờ, không ngủ hoặc gọi mạng. Chi phí O(attempts).

Khi áp dụng cho dịch vụ thật, cần thêm jitter, timeout, hủy yêu cầu và kiểm tra
tính idempotent. Không tự thử lại lỗi xác thực hoặc yêu cầu ghi không an toàn.

```powershell
python -m unittest exercises.test_retry_schedule -v
```
