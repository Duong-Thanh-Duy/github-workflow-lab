# Đoạn liên tiếp có tổng lớn nhất

`max_subarray([-2, 3, -1, 4, -5])` trả `(1, 4, 6)`: index đầu bao gồm, index
cuối không bao gồm, tổng bằng 6. Đoạn luôn không rỗng; nếu toàn số âm thì chọn
phần tử lớn nhất. Khi hòa giữ khoảng được phát hiện đầu tiên lúc quét trái sang phải.

Thuật toán Kadane O(n). Bản này copy iterable thành danh sách để kiểm tra kiểu,
nên bộ nhớ O(n). Chỉ nhận số nguyên, từ chối boolean và danh sách rỗng.

```powershell
python -m unittest exercises.test_max_subarray -v
```
