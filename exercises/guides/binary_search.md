# Tìm vị trí chèn bằng tìm kiếm nhị phân

`lower_bound([1, 2, 2, 4], 2)` trả `1`, vị trí đầu tiên có giá trị ít nhất bằng
target. Nếu target lớn hơn mọi phần tử thì trả độ dài danh sách; rỗng trả 0.

Tiền điều kiện: sequence đã sắp tăng, các giá trị so sánh được và truy cập theo
index O(1). Hàm không quét kiểm tra thứ tự để giữ chi phí O(log n), bộ nhớ O(1).
Không dùng với dữ liệu chưa sắp, NaN hoặc kiểu so sánh không nhất quán.

```powershell
python -m unittest exercises.test_binary_search -v
```
