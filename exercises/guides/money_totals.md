# Tổng số thập phân chính xác

`total_amount(["0.1", "0.2"])` trả `Decimal("0.30")`. Nhận chuỗi thập phân,
`Decimal`, số nguyên; từ chối float để tránh mang sai số nhị phân vào phép tính.
Giới hạn mỗi khoản có trị tuyệt đối tối đa 1e12 và tối đa 6 chữ số thập phân.

Cộng chính xác trước, làm tròn tổng một lần bằng HALF_UP. Khoản âm được phép
để biểu diễn hoàn tiền; không xử lý tỷ giá hoặc tự xác định đơn vị tiền tệ.
Chi phí O(n) thời gian và bộ nhớ. Chỉ là bài tập tính tổng, không phải sổ kế toán.

```powershell
python -m unittest exercises.test_money_totals -v
```
