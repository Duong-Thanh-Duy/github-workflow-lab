# Bậc vào và bậc ra của graph có hướng

Trả dict tên node -> (bậc vào,bậc ra), giữ thứ tự node. Cạnh lặp chỉ tính một lần; self-loop đóng góp 1 cho cả vào và ra.

O(V + E) thời gian và bộ nhớ nhờ validator tạo bản sao và loại cạnh lặp.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_graph_degrees -v
```
