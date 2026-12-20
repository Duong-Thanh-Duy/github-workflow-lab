# Làm mượt mũ một tham số

Khởi tạo bằng mẫu đầu, sau đó s=alpha*x+(1-alpha)*s trước. Alpha hữu hạn trong [0,1]. Dãy rỗng trả []; các mẫu hữu hạn và trị tuyệt đối tối đa 1e100.

O(n) thời gian và bộ nhớ kết quả. Đây là xử lý dãy số, không phải mô hình dự báo đã được kiểm định.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_exponential_smoothing -v
```
