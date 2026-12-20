# Xoay danh sách

`rotate_right([1, 2, 3, 4], 1)` trả `[4, 1, 2, 3]`. Offset âm xoay trái,
offset lớn được quy về độ dài danh sách. Danh sách rỗng luôn trả `[]`.

Luôn trả danh sách mới, không thay đổi nguồn; phần tử không deep-copy.
Offset phải là số nguyên, không phải boolean. Chi phí O(n) thời gian và bộ nhớ.

```powershell
python -m unittest exercises.test_rotate_list -v
```
