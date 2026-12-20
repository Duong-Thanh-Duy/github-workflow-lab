# Truy vấn tổng nhiều khoảng

Mỗi query (start,end) dùng khoảng nửa mở [start,end). Chấp nhận khoảng rỗng; index ngoài nguồn hoặc đảo ngược gây ValueError.

O(n + q) thời gian, O(n + q) bộ nhớ. Dùng tổng tiền tố thay vì cộng lại mỗi query.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_range_sum_queries -v
```
