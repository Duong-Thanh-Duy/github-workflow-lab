# Làm phẳng dictionary với đường dẫn tuple

Nhận dictionary khóa chuỗi, duyệt dictionary con thành khóa tuple để tránh nhầm dấu chấm trong tên trường. Giữ dictionary con rỗng như giá trị lá; list và scalar là lá không deep-copy. Tối đa 32 cấp.

O(tổng độ dài đường dẫn) thời gian và bộ nhớ kết quả, cộng stack đệ quy có giới hạn.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_flatten_dictionary -v
```
