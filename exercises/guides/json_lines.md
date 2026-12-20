# JSON Lines có giới hạn

`parse_json_lines('{"id":1}\n{"id":2}')` đọc từng dòng thành dictionary.
Dòng trắng được bỏ qua, tối đa mặc định 10000 bản ghi. Header/BOM không được
tự động loại bỏ. Mỗi dòng phải là object; khóa trùng ở mọi cấp và các literal
NaN/Infinity bị từ chối. Lỗi chỉ rõ số dòng vật lý.

Hàm nhận toàn bộ chuỗi trong RAM, chưa giới hạn byte hay độ sâu. Ứng dụng tiếp
nhận dữ liệu ngoài cần giới hạn kích thước trước khi gọi. Chi phí O(n) theo văn bản.

```powershell
python -m unittest exercises.test_json_lines -v
```
