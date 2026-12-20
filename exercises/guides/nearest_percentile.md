# Phân vị theo nearest rank

Nhận dãy số hữu hạn có trị tuyệt đối tối đa 1e100 và percentile nguyên 0–100. Dùng nearest rank ceil(p*n/100), p=0 lấy nhỏ nhất. Không nội suy; dãy rỗng gây ValueError.

O(n log n) thời gian, O(n) bộ nhớ vì sắp bản sao.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_nearest_percentile -v
```
