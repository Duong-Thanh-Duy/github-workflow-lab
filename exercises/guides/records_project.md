# Chọn các trường của bản ghi

Danh sách trường phải không trùng và là chuỗi không rỗng. Mọi trường phải có ở mọi bản ghi. Trả dictionary mới chỉ chứa trường yêu cầu, đúng thứ tự; giá trị bên trong không deep-copy.

O(n × số trường) thời gian và bộ nhớ kết quả, cộng bước kiểm tra các bản ghi nguồn.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_records_project -v
```
