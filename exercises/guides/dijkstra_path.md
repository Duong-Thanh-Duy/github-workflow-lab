# Dijkstra với trọng số nguyên không âm

Graph có hướng dict tên node -> list/tuple các cặp (node đích, trọng số nguyên không âm). Trả (chi phí, đường đi), None nếu không tới được. Mọi node tham chiếu phải tồn tại.

O((V + E) log(V + E)) thời gian với heap có bản ghi cũ, O(V + E) bộ nhớ. Không hỗ trợ trọng số âm.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_dijkstra_path -v
```
