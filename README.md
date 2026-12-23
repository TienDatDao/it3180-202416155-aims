# AIMS-mini

Ứng dụng dòng lệnh quản lý giỏ hàng DVD trong bài thực hành Git và GitHub của học phần IT3180.

- Sinh viên: Dao Tien Dat
- MSSV: 202416155

## Chạy chương trình

Yêu cầu Python 3.10 trở lên. Ứng dụng chỉ dùng thư viện chuẩn của Python.

Mở terminal tại thư mục gốc của repository và chạy lệnh sau.

```bash
python main.py
```

Chương trình thêm ba DVD vào giỏ hàng và in thông tin từng đĩa theo thứ tự. Dòng cuối hiển thị `Total cost: 63.89 $`.

## Kiểm thử

Chạy bộ kiểm thử từ thư mục gốc của repository.

```bash
python -m unittest discover -s tests -v
```

Các kiểm thử trong `tests/test_cart.py` kiểm tra giới hạn 20 DVD và cách tính số tiền phải trả sau khi giảm giá. Ví dụ, với tổng tiền 100, `cart.total_cost_with_discount(20)` trả về 80 và giữ nguyên giá gốc. Tỷ lệ giảm hợp lệ từ 0% đến 100%.

## Tài liệu

- [Sơ đồ ca sử dụng và ví dụ tìm DVD theo tiêu đề](docs/use-case.md)
- [Lab 01 – Thiết lập môi trường và refactor](docs/answers-lab01.md)
- [Lab 02 – Nhánh tính năng và Pull Request](docs/answers-lab02.md)
- [Lab 03 – Sửa lỗi, xử lý xung đột và hoàn tác](docs/answers-lab03.md)
