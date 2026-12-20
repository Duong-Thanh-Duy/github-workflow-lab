# Đường đi ngắn nhất trên lưới

Ma trận chữ nhật không rỗng chỉ gồm số nguyên 0 (đi được) và 1 (chặn). Tọa độ hai đầu phải trong lưới. Đi bốn hướng, trả các tọa độ hoặc None nếu bị chặn/không tới được.

O(rows × columns) thời gian và bộ nhớ bằng BFS. Khi hòa xét lên, phải, xuống, trái.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_grid_shortest_path -v
```
