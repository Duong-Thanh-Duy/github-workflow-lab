# Đọc dữ liệu lồng nhau

`get_path({"users": [{"name": "Duy"}]}, ["users", 0, "name"])` trả `"Duy"`.
Path là chuỗi các đoạn, không phải biểu thức. Khóa chứa dấu chấm được giữ nguyên;
index danh sách không âm. Path rỗng trả chính object gốc, giá trị `None` vẫn hợp lệ.

Đoạn thiếu gây `KeyError` hoặc trả default nếu được truyền vào. Không sửa dữ
liệu và không deep-copy giá trị. Chi phí O(độ sâu path), bộ nhớ phụ O(1).

```powershell
python -m unittest exercises.test_nested_path -v
```
