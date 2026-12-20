# Trung bình trượt

`moving_average([2, 4, 6, 8], 2)` trả `[3, 5, 7]`. Chỉ trả kết quả cho cửa sổ
đầy đủ; cửa sổ lớn hơn số mẫu trả danh sách rỗng. Đầu vào hỗ trợ iterator và
không bị sửa. Boolean, chuỗi, NaN và Infinity gây `ValueError`.

Tính lại mỗi cửa sổ bằng `math.fsum` để giảm sai số cộng dồn, chia trước khi
cộng để tránh tràn với các mẫu lớn. Chi phí O(n × window) thời gian, bộ nhớ
phụ O(window) ngoài danh sách kết quả. Bản này ưu tiên độ rõ ràng và ổn định số.

```powershell
python -m unittest exercises.test_moving_average -v
```
