# Selection sort

Chọn phần tử nhỏ nhất của phần chưa sắp rồi đổi chỗ. Nhận số nguyên, trả danh sách mới; thuật toán không đảm bảo ổn định.

O(n²) so sánh, O(n) bộ nhớ để không sửa nguồn.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_selection_sort -v
```
