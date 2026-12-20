# Đọc số nguyên trong khoảng

Nhận chuỗi số nguyên ASCII, có thể có dấu +/-, tối đa 1000 chữ số. Không nhận khoảng trắng hoặc dạng số thực. Mặc định giới hạn signed 64-bit, có thể chỉ định low/high.

O(n) đọc chuỗi, chi phí số nguyên lớn phụ thuộc số bit; giới hạn 1000 chữ số trước khi chuyển kiểu.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_bounded_integer -v
```
