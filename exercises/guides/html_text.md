# Escape văn bản cho nội dung HTML

Escape &, <, > và hai kiểu dấu nháy bằng html.escape, trả chuỗi. Dùng cho văn bản hoặc giá trị thuộc tính đã đặt trong dấu nháy; không dùng để xác minh URL, JavaScript hoặc CSS.

O(n) thời gian và bộ nhớ. Gọi hai lần sẽ escape thêm, không phải hàm idempotent.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_html_text -v
```
