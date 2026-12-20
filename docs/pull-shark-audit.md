# Kiểm tra tiến độ Pull Shark

Cần Python 3.9+ và GitHub CLI (`gh`) đã đăng nhập. Công cụ chỉ đọc dữ liệu,
không tạo PR, không sửa tài khoản và không đọc token trực tiếp.

```powershell
python scripts/audit_pull_shark.py thanhduykx
python -m unittest discover -s scripts -p "test_*.py"
```

Lệnh dùng GraphQL `issueCount`, tránh nhầm giới hạn một trang kết quả với tổng PR.
Chỉ đếm PR do username chỉ định mở và đã merge; quyền của tài khoản đang đăng nhập
quyết định những repo riêng tư nào có thể tìm thấy. Lỗi mạng, đăng nhập, timeout
hoặc phản hồi không hợp lệ khiến lệnh trả mã lỗi thay vì báo tiến độ bằng 0.

Các mốc tham khảo: 2, 16, 128 và 1024 PR. Ví dụ 22 PR thì còn 106 tới mốc 128.
Nguồn cộng đồng: https://github.com/Schweinepriester/github-profile-achievements#tiers

Số tìm kiếm không chứng minh GitHub đã cấp huy hiệu. Kiểm tra trang
`https://github.com/USERNAME?tab=achievements` để xác nhận huy hiệu thực tế;
GitHub có thể xử lý chậm hoặc thay đổi điều kiện. Các cấp x2/x3/x4 vẫn thuộc
cùng một loại thành tựu, không phải ba loại huy hiệu khác nhau.
