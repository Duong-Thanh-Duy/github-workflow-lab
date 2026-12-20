# FIFO có giới hạn

`BoundedQueue(2)` cho phép tối đa 2 phần tử. `push` khi đầy gây `OverflowError`
và giữ nguyên hàng đợi; `pop` khi rỗng gây `IndexError`. Giá trị `None` hợp lệ.
Không âm thầm loại phần tử cũ như `deque(maxlen=...)`.

Chỉ là cấu trúc một luồng, không có khóa, chờ hoặc lưu bền. Với worker nhiều
luồng dùng `queue.Queue` trong thư viện chuẩn. `push`/`pop`/`len` O(1), bộ nhớ O(capacity).

```powershell
python -m unittest exercises.test_bounded_queue -v
```
