# Kiểm tra ngoặc lồng nhau

`balanced_delimiters("a(b[c]{d})")` trả True, `balanced_delimiters("([)]")`
trả False. Dùng stack để phát hiện ngoặc đóng sai loại, dư hoặc thiếu.

Mọi ký tự khác được bỏ qua nhưng dấu ngoặc trong chuỗi có nháy vẫn được tính.
Đây không phải parser JavaScript/Python/JSON. Chi phí O(n), bộ nhớ O(độ sâu).

```powershell
python -m unittest exercises.test_delimiters -v
```
