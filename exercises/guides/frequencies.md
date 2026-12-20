# Đếm từ Unicode

`word_frequencies("Hà HA\u0300 Nội")` gộp chữ hoa/thường và dấu tổ hợp để trả
`{"hà": 2, "nội": 1}`. Dấu nháy giữa các phần của từ được giữ, dấu nháy ngoài
từ bị bỏ. Dấu gạch dưới ngăn từ; chữ số vẫn được đếm.

Đây là bộ tách từ theo nhóm chữ/số, không phải phân tích ngôn ngữ tự nhiên cho
mọi ngôn ngữ. Chi phí O(n) thời gian, O(n) bộ nhớ tối đa theo độ dài văn bản.

```powershell
python -m unittest exercises.test_frequencies -v
```
