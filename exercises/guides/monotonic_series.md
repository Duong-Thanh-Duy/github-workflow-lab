# Phân loại chiều biến đổi của dãy

Trả increasing cho dãy không giảm có ít nhất một bước tăng, decreasing cho dãy không tăng có bước giảm, constant khi rỗng/một phần tử/mọi giá trị bằng nhau, unordered khi có cả hai chiều.

O(n) thời gian và bộ nhớ bản sao. Nhận số hữu hạn với trị tuyệt đối tối đa 1e100, từ chối boolean.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_monotonic_series -v
```
