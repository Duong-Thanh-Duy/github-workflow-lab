# Quicksort dùng stack

Phân hoạch quanh pivot giữa trên bản sao số nguyên. Dùng stack thay đệ quy; không đảm bảo ổn định.

O(n log n) trung bình, O(n²) xấu nhất; bộ nhớ O(n) gồm bản sao và stack.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_quick_sort -v
```
