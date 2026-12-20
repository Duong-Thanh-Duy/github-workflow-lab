# Giải nén đoạn ký tự có giới hạn

Nhận list/tuple các cặp (ký tự, số lần dương). Mỗi ký tự đúng một code point. Giới hạn kết quả mặc định 1000000 ký tự, từ chối trước khi cấp phát đoạn quá lớn.

O(k + n) thời gian và O(n) bộ nhớ, k số đoạn và n độ dài kết quả.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_run_length_decode -v
```
