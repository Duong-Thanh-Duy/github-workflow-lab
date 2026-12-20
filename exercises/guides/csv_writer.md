# Xuất CSV và giảm rủi ro công thức bảng tính

Nhận header không rỗng và hàng list/tuple chứa chuỗi, cùng số cột. Mặc định thêm nháy đơn trước ô bắt đầu bằng =,+,-,@ sau khoảng trắng. Cần vẫn kiểm soát cách phần mềm nhận mở tệp.

O(tổng văn bản) thời gian và bộ nhớ. Dùng csv.writer để xử lý dấu phẩy, nháy và xuống dòng.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_csv_writer -v
```
