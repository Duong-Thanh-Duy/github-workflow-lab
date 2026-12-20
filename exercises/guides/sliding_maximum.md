# Giá trị lớn nhất cửa sổ trượt

Nhận số nguyên và kích thước cửa sổ dương; chỉ trả các cửa sổ đầy đủ. Cửa sổ lớn hơn nguồn trả [].

O(n) thời gian nhờ deque đơn điệu, O(n) bộ nhớ gồm nguồn và kết quả; deque dùng O(window).

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_sliding_maximum -v
```
