# Các khoảng trống trong một cửa sổ

Nhận các khoảng bận nửa mở và hai đầu cửa sổ nguyên start<=end. Cắt phần bận ngoài cửa sổ, gộp phần bận chồng nhau, trả các khoảng rảnh dương.

O(n log n) thời gian, O(n) bộ nhớ; cửa sổ rỗng trả [].

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_interval_gaps -v
```
