# Khoảng cách sửa văn bản

`edit_distance("kitten", "sitting")` trả 3. Mỗi thao tác thêm, xóa hoặc thay
một code point có chi phí 1. Hoán đổi hai ký tự không phải thao tác riêng.
Hàm phân biệt hoa/thường và không chuẩn hóa Unicode tự động.

Dùng hai hàng quy hoạch động, bộ nhớ O(min(m, n)), thời gian O(m × n).
Giới hạn độ dài ở ứng dụng khi nhận văn bản ngoài để tránh công việc quá lớn.

```powershell
python -m unittest exercises.test_edit_distance -v
```
