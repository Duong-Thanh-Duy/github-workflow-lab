# Thứ tự chạy công việc

`order_tasks({"test": ["build"], "build": []})` trả `["build", "test"]`.
Mỗi khóa là một công việc; giá trị là tập hoặc danh sách công việc tiên quyết.
Tham chiếu không tồn tại và chu trình đều gây `ValueError`; cạnh lặp chỉ tính
một lần. Với nhiều lựa chọn sẵn sàng, hàng đợi giữ thứ tự khám phá từ mapping.

Thuật toán Kahn dùng hàng đợi, không đệ quy. Chi phí O(V + E) thời gian và bộ nhớ.

```powershell
python -m unittest exercises.test_dependencies -v
```
