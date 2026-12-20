# Sắp bản ghi ổn định theo trường

Mọi bản ghi phải có trường khóa và các giá trị khóa phải so sánh được với nhau. Sắp ổn định, hỗ trợ reverse boolean. Trả bản ghi shallow-copy, không đổi thứ tự nguồn.

O(n log n) so sánh và O(n) bộ nhớ; việc so sánh khóa có thể tốn thêm chi phí.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_records_sort -v
```
