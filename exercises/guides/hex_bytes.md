# Đọc biểu diễn byte hexadecimal

Nhận chuỗi gồm các cặp chữ số hex ASCII, không có khoảng trắng hoặc tiền tố 0x. Tối đa 200000 ký tự; rỗng trả bytes rỗng. Đây chỉ là chuyển biểu diễn dữ liệu.

O(n) thời gian và bộ nhớ theo số ký tự hex.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_hex_bytes -v
```
