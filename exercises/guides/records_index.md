# Lập chỉ mục bản ghi theo khóa duy nhất

Trả dict khóa -> shallow-copy bản ghi. Mọi bản ghi phải có trường chỉ định và khóa hashable; khóa trùng bị từ chối để tránh âm thầm ghi đè dữ liệu.

O(n) thời gian trung bình, O(n) bộ nhớ. None là khóa hợp lệ; quy tắc so sánh theo Python.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_records_index -v
```
