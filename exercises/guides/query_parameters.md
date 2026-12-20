# Nối tham số URL

`append_query("https://example.com/?a=1#top", [("a", "2")])` giữ cả hai khóa `a`
và fragment `#top`. Giá trị được percent-encode bằng thư viện chuẩn. Nhận HTTP(S)
tuyệt đối, không nhận thông tin đăng nhập trong URL, ký tự điều khiển hoặc port sai.
Tối đa tổng cộng 1000 cặp; mọi khóa và giá trị phải là chuỗi.

Hàm không gọi mạng và không chứng minh đích URL an toàn cho SSRF. Encoding có
thể chuẩn hóa cách viết query nhưng giữ các cặp theo thứ tự. Chi phí O(n).

```powershell
python -m unittest exercises.test_query_parameters -v
```
