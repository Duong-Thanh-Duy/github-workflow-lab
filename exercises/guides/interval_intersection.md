# Giao hai bộ khoảng nửa mở

Mỗi nguồn là list/tuple khoảng nguyên, được sắp lại và phải không tự chồng lấn. Khoảng rỗng bỏ qua. Chỉ trả giao có độ dài dương, các đầu mút chạm nhau không phải giao.

O(n log n + m log m) gồm sắp nguồn, bước quét hai con trỏ O(n+m), bộ nhớ O(n+m).

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_interval_intersection -v
```
