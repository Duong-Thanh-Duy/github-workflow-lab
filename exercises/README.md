# Bài thực hành Python

Cần Python 3.10 trở lên, không cần cài thư viện ngoài. Mỗi bài gồm một module,
một tệp `test_*.py` và một hướng dẫn trong `guides/`.

Chạy từ thư mục gốc repo:

```powershell
python -m unittest discover -s exercises -t . -v
python -m unittest exercises.test_intervals -v
```

Mỗi PR bổ sung một bài hoàn chỉnh, giữ nguyên các bài trước. Kiểm thử dùng dữ
liệu mẫu, không kết nối dịch vụ hay thay đổi dữ liệu người dùng. Kết quả kiểm
thử cục bộ và CI được ghi riêng trong mô tả PR.
