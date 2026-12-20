# Merge sort trên số nguyên

Nhận iterable số nguyên, trả danh sách tăng mới; giữ thứ tự tương đối của phần tử bằng nhau. Từ chối boolean và giá trị không nguyên.

O(n log n) thời gian, O(n) bộ nhớ phụ; dùng đệ quy theo chiều sâu log n.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_merge_sort -v
```
