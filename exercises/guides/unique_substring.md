# Chuỗi con dài nhất không lặp ký tự

Trả chuỗi con liên tiếp dài nhất có các code point khác nhau. Hòa chọn chuỗi xuất hiện đầu, rỗng trả chuỗi rỗng.

O(n) thời gian trung bình, O(số ký tự khác nhau) bộ nhớ cho bảng vị trí.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_unique_substring -v
```
