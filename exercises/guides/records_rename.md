# Đổi tên trường có phát hiện xung đột

Mapping là dict tên cũ -> tên mới, đều chuỗi không rỗng. Tên nguồn không có được bỏ qua. Nếu hai trường của cùng bản ghi dẫn tới một tên đích thì từ chối thay vì ghi đè.

O(tổng số trường + kích thước mapping) thời gian và bộ nhớ kết quả; không sửa bản ghi nguồn.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_records_rename -v
```
