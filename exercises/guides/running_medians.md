# Trung vị trực tuyến bằng hai heap

Sau mỗi số nguyên đầu vào, trả trung vị của toàn bộ tiền tố. Với số lượng chẵn, trả Fraction chính xác thay vì làm tròn float.

O(n log n) thời gian, O(n) bộ nhớ; min-heap và max-heap giữ hai nửa đã cân bằng.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_running_medians -v
```
