# Gộp các khoảng đóng

`merge_intervals([(3, 5), (1, 3), (8, 8)])` trả `[(1, 5), (8, 8)]`.
Hai khoảng có chung đầu mút được gộp; hai khoảng chỉ nằm cạnh nhau không được
gộp. Chấp nhận số nguyên âm và khoảng một điểm; từ chối boolean, số thực và
khoảng đảo ngược. Hàm tạo danh sách mới, không sửa đầu vào.

Chi phí: O(n log n) thời gian do sắp xếp, O(n) bộ nhớ.

```powershell
python -m unittest exercises.test_intervals -v
```
