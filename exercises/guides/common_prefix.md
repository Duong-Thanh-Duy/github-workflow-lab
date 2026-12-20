# Tiền tố chung dài nhất

Nhận list/tuple chuỗi, trả tiền tố chung phân biệt hoa/thường và code point. Rỗng trả chuỗi rỗng, không tự chuẩn hóa Unicode.

O(n × m) thời gian với m độ dài tiền tố ngắn nhất; O(m) bộ nhớ kết quả.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_common_prefix -v
```
