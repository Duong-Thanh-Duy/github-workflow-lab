# Insertion sort

Chèn lần lượt số nguyên vào đoạn đầu đã sắp; trả bản sao, hỗ trợ số âm và trùng. Kiểu không nguyên bị từ chối.

O(n²) xấu nhất, O(n) tốt nhất với nguồn đã sắp; O(n) bộ nhớ vì giữ bản sao.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_insertion_sort -v
```
