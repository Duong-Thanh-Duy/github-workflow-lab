# Liệt kê cặp khoảng chồng lấn

Nhận list/tuple các khoảng nguyên nửa mở. Trả cặp index gốc (i,j), i<j, có giao dương. Khoảng rỗng bỏ qua, đầu mút chạm nhau không chồng lấn.

O(n²) thời gian và bộ nhớ tối đa vì số cặp có thể là n(n-1)/2; phù hợp bài tập nhỏ.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_overlapping_pairs -v
```
