# Tách dictionary theo tập khóa

Nhận dictionary tên khóa chuỗi không rỗng và list/tuple khóa chọn. Trả (phần được chọn, phần còn lại), giữ thứ tự khóa nguồn. Khóa chọn không có thì bỏ qua; giá trị không deep-copy.

O(n+k) thời gian trung bình và O(n+k) bộ nhớ, với k số khóa chọn.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_dictionary_partition -v
```
