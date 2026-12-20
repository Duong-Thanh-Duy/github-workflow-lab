# Thụt lề khối văn bản

Thêm số dấu cách không âm vào mỗi dòng theo splitlines(keepends=True), giữ nguyên các kiểu newline và dòng trắng. Rỗng trả rỗng, không thêm newline mới.

O(n + dòng × độ thụt) thời gian và bộ nhớ; độ thụt tối đa 256 để tránh nhầm cấu hình.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_indent_block -v
```
