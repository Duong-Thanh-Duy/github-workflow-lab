# Chia iterator thành lô

`list(chunks(range(5), 2))` trả `[[0, 1], [2, 3], [4]]`. Mỗi lô là danh sách
mới; lô cuối có thể thiếu phần tử. Hàm chỉ đọc nguồn khi gọi `next`, nên có thể
lấy hữu hạn lô từ nguồn vô hạn. `size` sai bị từ chối ngay khi gọi hàm.

Hàm giữ iterator của nguồn và tiêu thụ nó một lần. Không tự giới hạn `size` cho
ứng dụng: bên gọi cần chọn giới hạn phù hợp. Chi phí O(n), bộ nhớ O(size).

```powershell
python -m unittest exercises.test_chunks -v
```
