# Liệt kê ngày làm việc

Ngày đầu/cuối là chuỗi YYYY-MM-DD và được tính bao gồm. Loại thứ Bảy, Chủ nhật và danh sách ngày nghỉ chỉ định. Không tự suy đoán ngày nghỉ pháp định. Tối đa 3660 ngày, khoảng đảo ngược bị từ chối.

O(số ngày + số ngày nghỉ) thời gian và bộ nhớ.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_business_days -v
```
