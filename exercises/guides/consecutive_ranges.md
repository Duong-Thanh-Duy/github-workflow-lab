# Gom số nguyên liên tiếp

`consecutive_ranges([3, 1, 2, 2, 8])` trả `[(1, 3), (8, 8)]`. Loại trùng,
sắp tăng và gom các số cách nhau đúng 1 thành khoảng đóng. Số âm hợp lệ;
boolean, số thực và chuỗi bị từ chối. Không thay đổi đầu vào.

Chi phí O(n + u log u) trung bình với u giá trị khác nhau, bộ nhớ O(u).

```powershell
python -m unittest exercises.test_consecutive_ranges -v
```
