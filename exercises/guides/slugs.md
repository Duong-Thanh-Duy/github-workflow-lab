# Slug tiếng Việt

`make_slug("Đường đến Hà Nội")` trả `"duong-den-ha-noi"`. Hàm bỏ dấu Latin,
đổi đ/Đ thành d/D, gom dấu phân cách và giới hạn độ dài mặc định 80 ký tự.
Phần chữ ngoài bảng ASCII có thể bị loại; nhãn không còn ký tự hợp lệ trả `""`.

Slug có thể trùng và không phải mã định danh. Ứng dụng cần khóa riêng, xử lý
slug rỗng và kiểm tra trùng. Chi phí O(n) thời gian và bộ nhớ theo độ dài nhãn.

```powershell
python -m unittest exercises.test_slugs -v
```
