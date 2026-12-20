# Số phòng tối thiểu cho các cuộc hẹn

Nhận các khoảng nguyên nửa mở [start,end), nguồn có thể chưa sắp. Khoảng rỗng được bỏ qua. Cuộc hẹn kết thúc đúng lúc cuộc sau bắt đầu có thể dùng chung phòng.

O(n log n) thời gian, O(n) bộ nhớ gồm sắp xếp và min-heap thời điểm kết thúc.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_meeting_rooms -v
```
