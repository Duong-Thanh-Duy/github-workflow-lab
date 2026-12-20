# Gộp cấu hình JSON-like có giới hạn độ sâu

Hai đầu vào phải là dictionary khóa chuỗi. Dictionary con được gộp, các giá trị khác lấy bên phải; list được thay toàn bộ. Sao chép cấu trúc, chỉ nhận scalar JSON-like hữu hạn, list và dict, độ sâu tối đa 32.

O(n × độ sâu) xấu nhất do clone các nhánh khi gộp, độ sâu được giới hạn 32. Bộ nhớ phụ thuộc kích thước kết quả.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_deep_merge -v
```
