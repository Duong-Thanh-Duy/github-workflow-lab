# Tìm phần tử chiếm đa số tuyệt đối

Dùng Boyer–Moore chọn ứng viên rồi đếm lại để xác minh xuất hiện hơn n/2 lần. Không có hoặc nguồn rỗng trả None.

O(n) thời gian, O(n) bộ nhớ do lưu iterable để đếm lại; phần bầu chọn dùng O(1) bộ nhớ.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_majority_value -v
```
