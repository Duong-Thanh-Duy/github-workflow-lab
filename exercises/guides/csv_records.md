# Đọc CSV có kiểm tra cấu trúc

`parse_csv_records("name,age\nDuy,21\n")` trả một danh sách dictionary chuỗi.
Hỗ trợ BOM UTF-8, dấu phẩy trong ô có ngoặc kép, nội dung nhiều dòng và Unicode.
Dòng trống sau header được bỏ qua; ô rỗng được giữ. Header trùng, header trắng,
số cột sai và dấu ngoặc kép chưa đóng gây `ValueError`.

Không tự đổi kiểu dữ liệu hoặc bỏ khoảng trắng trong giá trị. Hàm giữ toàn bộ
kết quả trong RAM, phù hợp bài tập/tệp nhỏ. Chi phí O(n) theo kích thước văn bản.

```powershell
python -m unittest exercises.test_csv_records -v
```
