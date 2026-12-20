# Rút gọn văn bản theo giới hạn code point

Bỏ khoảng trắng ngoài, gom khoảng trắng trong thành một dấu cách. Nếu vượt giới hạn thì cắt và thêm dấu …; giới hạn gồm cả dấu này. Không đảm bảo ranh giới từ hoặc grapheme.

O(n) thời gian và bộ nhớ để chuẩn hóa văn bản; giới hạn phải dương.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_text_excerpt -v
```
