# Đánh số dòng văn bản

Nhận văn bản và số dòng đầu không âm. Dùng splitlines, không tạo dòng giả chỉ vì có newline cuối. Đệm số bên trái theo số dòng cuối; rỗng trả chuỗi rỗng.

O(n) thời gian và bộ nhớ theo độ dài văn bản.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_line_numbers -v
```
