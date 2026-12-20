# Nhóm bản ghi theo một trường

Nhận list/tuple dictionary có tên trường là chuỗi không rỗng. Trường nhóm bắt buộc tồn tại và có giá trị hashable, kể cả None. Giữ thứ tự nhóm và bản ghi, shallow-copy từng bản ghi.

O(n) thời gian trung bình, O(n) bộ nhớ. Dùng quy tắc bằng nhau của khóa Python.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_records_group -v
```
