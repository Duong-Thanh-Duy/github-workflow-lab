# Giới hạn cửa sổ trượt

`SlidingWindow(2, 10)` cho phép tối đa 2 sự kiện trong khoảng `(now - 10, now]`.
Truyền thời gian từ đồng hồ đơn điệu vào `allow(now)`; sự kiện đúng đầu mút
hết hạn được loại. Yêu cầu bị từ chối không kéo dài cửa sổ. Thời gian đi lùi
hoặc không hữu hạn bị từ chối.

Mỗi instance chỉ dùng trong một luồng và một tiến trình; đây không phải bộ giới
hạn phân tán. Chi phí O(1) trung bình mỗi sự kiện, O(limit) bộ nhớ.

```powershell
python -m unittest exercises.test_rate_window -v
```
