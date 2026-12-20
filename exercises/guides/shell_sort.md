# Shell sort với gap chia đôi

Sắp chèn trên các dãy con cách nhau gap, giảm gap bằng phép chia đôi. Nhận số nguyên, trả bản sao.

O(n²) xấu nhất với dãy gap đơn giản này; O(n) bộ nhớ gồm bản sao.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_shell_sort -v
```
