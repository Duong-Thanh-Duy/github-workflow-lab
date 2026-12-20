# Chia công việc thành các tầng phụ thuộc

Mapping task -> các task tiên quyết. Trả các tầng có thể bắt đầu sau khi tầng trước xong, mỗi tầng sắp theo tên. Chu trình hoặc tham chiếu thiếu bị từ chối.

O(V log V + E) thời gian, O(V + E) bộ nhớ. Đây là thứ tự phụ thuộc, không phải ước lượng thời gian thực thi.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_task_layers -v
```
