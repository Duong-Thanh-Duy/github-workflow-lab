# Tích hợp đọc và ghi CSV

Bài csv_roundtrip kết hợp bộ ghi CSV và bộ đọc kiểm tra cấu trúc. Header phải duy nhất, không trắng; các hàng có cùng số cột và mọi ô là chuỗi.

Chạy: python -m unittest exercises.test_csv_roundtrip -v

Kiểm tra Unicode, dấu phẩy, nháy kép, nội dung nhiều dòng và ô rỗng. Dữ liệu được giữ trong RAM. Bài tích hợp tắt neutralize để kiểm tra bảo toàn nguyên văn; khi xuất cho bảng tính nên dùng write_csv với thiết lập mặc định và kiểm soát cách mở tệp.

Độ phức tạp O(tổng độ dài CSV) thời gian và bộ nhớ. Đây là bài thực hành của hai tài khoản thanhduykx và Duong-Thanh-Duy thuộc cùng một chủ sở hữu.
