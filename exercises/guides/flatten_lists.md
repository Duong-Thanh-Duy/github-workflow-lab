# Làm phẳng danh sách lồng nhau

`flatten_lists([1, [2, [3]], "ab"])` trả `[1, 2, 3, "ab"]`. Chỉ danh sách
được mở rộng; chuỗi, tuple, dictionary được giữ như một giá trị. Không sửa nguồn.
Hàm dùng stack iterator để xử lý độ sâu lớn mà không đệ quy.

Phát hiện chu trình trên nhánh đang duyệt. Một danh sách con xuất hiện nhiều
lần ở các nhánh khác nhau vẫn được mở rộng đầy đủ. Chi phí O(số nút được duyệt),
bộ nhớ phụ O(độ sâu) ngoài kết quả; các cấu trúc chia sẻ có thể tạo kết quả lớn.

```powershell
python -m unittest exercises.test_flatten_lists -v
```
