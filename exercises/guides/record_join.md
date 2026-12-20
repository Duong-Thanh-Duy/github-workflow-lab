# Left join bản ghi trong bộ nhớ

`left_join([{"id": 1}, {"id": 2}], [{"id": 1, "name": "Duy"}], "id")`
giữ đủ hai bản ghi trái, trả tuple `(trái, phải)`; bên phải không có thì là `None`.
Giữ thứ tự và khóa lặp bên trái, từ chối khóa lặp bên phải để tránh nhân bản ghi.
Khóa bắt buộc có giá trị khác null và hashable; dùng quy tắc so sánh khóa của Python.

Kết quả shallow-copy dictionary ở hai phía, không gộp các trường trùng tên.
Chi phí trung bình O(L + R), bộ nhớ O(L + R). Phù hợp dữ liệu vừa trong RAM.

```powershell
python -m unittest exercises.test_record_join -v
```
