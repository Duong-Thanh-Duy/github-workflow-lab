# Cache LRU

`LruCache(2)` giữ tối đa 2 cặp khóa/giá trị. Đọc thành công hoặc cập nhật khóa
đưa nó về cuối; khi vượt sức chứa, phần tử ít dùng gần đây nhất bị bỏ.
`get(key, default)` phân biệt giá trị `None` đã lưu với khóa chưa có bằng default.
`items()` trả snapshot tuple theo thứ tự cũ đến mới; giá trị bên trong không deep-copy.

Chỉ dùng trong một luồng, không có TTL hoặc lưu bền. Các khóa phải hashable.
`get`/`put` trung bình O(1), `items` O(capacity), bộ nhớ O(capacity).

```powershell
python -m unittest exercises.test_lru_cache -v
```
