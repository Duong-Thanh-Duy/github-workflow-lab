# Counting sort có giới hạn miền

Hỗ trợ số nguyên âm bằng offset. Chỉ cho phép chênh lệch max-min tối đa 100000 để giới hạn bảng đếm; rỗng trả [].

O(n + k) thời gian và O(n + k) bộ nhớ, k là độ rộng miền giá trị.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_counting_sort -v
```
