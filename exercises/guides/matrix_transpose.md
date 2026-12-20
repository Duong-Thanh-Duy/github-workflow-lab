# Chuyển vị ma trận

`transpose([[1, 2, 3], [4, 5, 6]])` trả `[[1, 4], [2, 5], [3, 6]]`.
Mọi hàng phải có cùng độ dài; không âm thầm cắt dữ liệu như `zip` trên các
hàng lệch độ dài. Ma trận không hàng hoặc chỉ có các hàng rỗng trả `[]`.

Nhận iterable cho hàng và ma trận. Kết quả tạo danh sách hàng mới, nhưng phần
tử bên trong không deep-copy. Chi phí O(rows × columns) thời gian và bộ nhớ.

```powershell
python -m unittest exercises.test_matrix_transpose -v
```
