# Phương sai mẫu hai lượt

Cần ít nhất hai số hữu hạn có trị tuyệt đối tối đa 1e100. Tính trung bình rồi tổng bình phương độ lệch, chia n-1. Đây là phương sai mẫu, không chia n như phương sai quần thể.

O(n) thời gian và bộ nhớ để lưu nguồn cho hai lượt; math.fsum giảm lỗi cộng dồn nhưng không loại hết sai số float.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_sample_variance -v
```
