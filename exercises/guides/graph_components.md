# Thành phần liên thông khi bỏ hướng

Nhận graph tên node, coi mỗi cạnh là vô hướng để tìm các thành phần. Trả danh sách nhóm node đã sắp, thứ tự nhóm theo node nhỏ nhất. Node cô lập tạo nhóm một phần tử.

O(V log V + E) thời gian, O(V + E) bộ nhớ, gồm bước sắp tên để có kết quả ổn định.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_graph_components -v
```
