# Đọc boolean với tập giá trị rõ ràng

Nhận chuỗi, bỏ khoảng trắng ngoài và casefold. True: true/yes/1/on; False: false/no/0/off. Không dựa vào truthiness của chuỗi.

O(n) thời gian và bộ nhớ theo độ dài đầu vào.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_parse_boolean -v
```
