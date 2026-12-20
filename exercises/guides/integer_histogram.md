# Histogram số nguyên với biên rõ ràng

Biên nguyên tăng nghiêm ngặt và có ít nhất hai giá trị. Các bin là [low,high), riêng bin cuối gồm cả biên cao. Giá trị ngoài miền bị từ chối thay vì bỏ qua.

O(n log b + b) thời gian, O(n+b) bộ nhớ gồm bản sao dữ liệu; b là số bin.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_integer_histogram -v
```
