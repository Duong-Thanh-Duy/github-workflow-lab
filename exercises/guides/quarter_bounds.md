# Khoảng quý theo tháng đầu năm tài chính

Nhận ngày ISO và tháng bắt đầu năm tài chính 1–12. Trả ngày đầu/cuối quý chứa ngày đó. Quý dài đúng ba tháng lịch, có thể đi qua năm mới.

O(1) thời gian và bộ nhớ; từ chối kết quả ngoài miền năm 1–9999.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_quarter_bounds -v
```
