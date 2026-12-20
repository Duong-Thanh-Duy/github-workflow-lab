# Tổng độ dài hợp các khoảng

Nhận khoảng nguyên nửa mở bất kỳ thứ tự, có thể chồng nhau. Trả tổng độ dài được phủ, không đếm phần chồng hai lần. Khoảng rỗng bỏ qua.

O(n log n) thời gian, O(n) bộ nhớ cho bản sao đã sắp.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_interval_coverage -v
```
