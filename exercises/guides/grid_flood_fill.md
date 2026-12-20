# Flood fill bốn hướng trên bản sao

Nhận ma trận số nguyên hình chữ nhật không rỗng, tọa độ (row,col) hợp lệ và giá trị thay thế nguyên. Chỉ thay vùng liên thông bốn hướng cùng giá trị với ô đầu; không sửa ma trận nguồn.

O(rows × columns) thời gian và bộ nhớ; dùng stack, không đệ quy.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_grid_flood_fill -v
```
