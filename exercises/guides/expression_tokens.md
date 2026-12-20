# Tách token biểu thức số học

Nhận văn bản tối đa 10000 ký tự; trả số nguyên ASCII và các ký hiệu +,-,*,/,(,). Bỏ khoảng trắng, tối đa 100 chữ số/token. Chỉ tách token, không đánh giá hay xác minh ngữ pháp biểu thức.

O(n) thời gian và bộ nhớ. Không coi tên hàm, thuộc tính hay biến là token hợp lệ.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_expression_tokens -v
```
