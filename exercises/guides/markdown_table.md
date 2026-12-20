# Tạo bảng Markdown từ các ô chuỗi

Header là list/tuple không rỗng, mỗi ô là chuỗi; mọi hàng cùng số cột. Escape HTML, backslash, pipe và đổi xuống dòng thành <br>. Không vô hiệu hóa cú pháp Markdown nội tuyến.

O(tổng độ dài văn bản) thời gian và bộ nhớ.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_markdown_table -v
```
