# Trung bình có trọng số

Dãy giá trị và trọng số cùng độ dài, không rỗng; trọng số không âm và tổng dương. Số hữu hạn với trị tuyệt đối tối đa 1e100. Dùng math.fsum, không làm tròn kết quả.

O(n) thời gian và bộ nhớ gồm bản sao hai nguồn. Kết quả dùng số thực nhị phân, không thay thế phép tính Decimal.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_weighted_mean -v
```
