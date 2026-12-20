# Tính biểu thức hậu tố số nguyên

Token là list/tuple chuỗi, số nguyên có tối đa 100 chữ số ASCII và phép +,-,*,//. Phép // làm tròn xuống như Python. Không dùng eval. Tối đa 10000 token, kết quả trung gian tối đa 4096 bit, chia 0 hoặc stack sai gây ValueError.

O(số token) thao tác stack, còn chi phí tính số nguyên phụ thuộc số bit; O(số token) bộ nhớ tối đa.

Các kiểm thử dùng ví dụ có kết quả biết trước, kiểm tra đầu vào sai và xác nhận
hàm không sửa dữ liệu nguồn. Không dùng dữ liệu người dùng hoặc gọi dịch vụ ngoài.

```powershell
python -m unittest exercises.test_rpn_calculator -v
```
