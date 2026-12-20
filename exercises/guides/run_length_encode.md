# Mã hóa độ dài đoạn ký tự

Chuyển chuỗi thành danh sách (code point, số lần liên tiếp). Không chuẩn hóa Unicode và không gộp các đoạn cùng ký tự ở vị trí khác nhau.

O(n) thời gian, O(số đoạn) bộ nhớ. Đây là nén biểu diễn đơn giản, không phải mã hóa bảo mật.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_run_length_encode -v
```
