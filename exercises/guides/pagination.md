# Phân trang theo tổng số phần tử

`paginate(41, page=2, size=20)` có offset 20, tổng 3 trang và còn trang sau.
Trang bắt đầu từ 1, tối đa mặc định 100 phần tử/trang. Trang vượt tổng số
trang giữ nguyên yêu cầu và không có trang sau. Tập rỗng có 0 trang.

Kết quả bất biến; số nguyên không hợp lệ và boolean bị từ chối. Hàm chỉ tính
metadata; khi dùng với cơ sở dữ liệu vẫn cần thứ tự sắp xếp ổn định.
Chi phí O(1) thời gian và bộ nhớ.

```powershell
python -m unittest exercises.test_pagination -v
```
