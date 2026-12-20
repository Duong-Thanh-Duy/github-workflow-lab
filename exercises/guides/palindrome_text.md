# Kiểm tra palindrome của văn bản

Chuẩn hóa NFC, casefold, giữ các ký tự chữ/số Unicode rồi kiểm tra đọc xuôi ngược. Dấu phụ được giữ; chuỗi sau lọc rỗng được coi là palindrome.

O(n) thời gian và bộ nhớ.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_palindrome_text -v
```
