# Nhóm chuỗi có cùng tập ký tự

Nhận list/tuple chuỗi. Chuẩn hóa NFC và casefold để tạo khóa, giữ nguyên nhãn gốc trong kết quả. Thứ tự nhóm và nhãn theo lần xuất hiện đầu; khoảng trắng vẫn là ký tự.

O(tổng m log m) để sắp ký tự từng chuỗi; O(tổng độ dài) bộ nhớ.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_anagram_groups -v
```
