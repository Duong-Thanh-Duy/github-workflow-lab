# Đọc kích thước byte rõ đơn vị

`parse_byte_size("1 KB")` trả 1000; `parse_byte_size("1 KiB")` trả 1024.
Hỗ trợ B, KB, MB, GB và KiB, MiB, GiB, phân biệt hoa/thường. Số nguyên không âm
có 1–12 chữ số, giữa số và đơn vị cho phép tối đa một dấu cách ASCII.

Không đoán `K`, `kb`, số thập phân hoặc đơn vị thiếu. Giữ số nguyên Python,
không làm tròn. Thời gian và bộ nhớ O(n) theo độ dài đầu vào có giới hạn.

```powershell
python -m unittest exercises.test_byte_size -v
```
