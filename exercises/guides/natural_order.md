# Sắp xếp nhãn có số

`natural_order(["file10", "file2", "file1"])` trả thứ tự file1, file2, file10.
Phần chữ được casefold; các nhóm chữ số ASCII được so sánh theo giá trị nguyên
bằng độ dài và chuỗi, không chuyển sang int nên xử lý được nhóm số rất dài.
Các nhãn tương đương như `a02` và `A2` giữ thứ tự ban đầu.

Không phải sắp xếp ngôn ngữ theo locale và không hiểu số âm/thập phân. Tạo danh
sách mới; chi phí O(n log n × m) trong trường hợp so sánh key dài m, bộ nhớ O(n × m).

```powershell
python -m unittest exercises.test_natural_order -v
```
