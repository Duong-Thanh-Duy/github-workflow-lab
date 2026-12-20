# So sánh hai snapshot bản ghi

Hai nguồn có khóa duy nhất, cùng tên trường khóa. Trả added theo thứ tự nguồn mới, removed theo nguồn cũ, changed là cặp (cũ,mới) theo nguồn mới. Dùng so sánh dictionary đầy đủ để phát hiện thay đổi.

O(n+m) thời gian trung bình ngoài chi phí so sánh giá trị lồng nhau; O(n+m) bộ nhớ.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_records_diff -v
```
