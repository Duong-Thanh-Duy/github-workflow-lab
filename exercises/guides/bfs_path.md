# Đường đi ít cạnh nhất bằng BFS

Nhận graph có hướng dạng dict tên node -> list/tuple tên hàng xóm. Node phải có tên chuỗi không rỗng và mọi tham chiếu phải tồn tại. Trả đường đi gồm hai đầu; không tới được trả None.

O(V + E) thời gian và bộ nhớ. BFS phù hợp cạnh không trọng số; khi hòa giữ thứ tự hàng xóm.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_bfs_path -v
```
