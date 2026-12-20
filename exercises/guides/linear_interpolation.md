# Nội suy tuyến tính theo các mốc

X và Y cùng độ dài ít nhất 2, X tăng nghiêm ngặt. Chỉ nội suy trong miền; clamp=True trả giá trị đầu/cuối khi ngoài miền. Mọi số hữu hạn, trị tuyệt đối tối đa 1e100.

O(n) kiểm tra đầu vào, O(log n) tìm đoạn và O(n) bộ nhớ bản sao.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_linear_interpolation -v
```
