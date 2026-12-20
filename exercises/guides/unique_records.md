# Bỏ bản ghi trùng theo khóa

`unique_records([{"id": 2}, {"id": 1}, {"id": 2}], "id")` giữ hai bản ghi đầu.
Giữ thứ tự, chọn lần xuất hiện đầu tiên và shallow-copy dictionary được giữ.
Mọi bản ghi phải có trường được chỉ định; khóa phải hashable. `None` là khóa
hợp lệ, khác với trường không tồn tại. Dùng quy tắc so sánh khóa của Python.

Chi phí trung bình O(n), bộ nhớ O(số khóa khác nhau). Không sửa nguồn và không
tự hợp nhất các thuộc tính khác nhau của những bản ghi cùng khóa.

```powershell
python -m unittest exercises.test_unique_records -v
```
