# Ngày có weekday kế tiếp

Nhận ngày ISO và weekday 0–6, mặc định tìm ngày sau ngày đầu vào. include_today=True cho phép trả chính ngày đó. Không vượt miền năm 1–9999.

O(1) thời gian và bộ nhớ.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_next_weekday -v
```
