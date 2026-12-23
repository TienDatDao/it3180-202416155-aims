# Các ca sử dụng của AIMS-mini

Ở Lab 02, người dùng có thể thêm hoặc bỏ DVD, xem chi tiết giỏ hàng và tìm DVD theo tiêu đề. Sơ đồ mô tả các thao tác mà mã nguồn hỗ trợ. Chương trình mẫu `main.py` minh họa việc thêm ba DVD và in giỏ hàng.

```mermaid
flowchart LR
    user["Người dùng"]
    subgraph app["AIMS-mini"]
        addDvd(["Thêm DVD vào giỏ"])
        removeDvd(["Bỏ DVD khỏi giỏ"])
        viewCart(["Xem giỏ hàng và tổng tiền"])
        searchTitle(["Tìm DVD theo tiêu đề"])
    end
    user --- addDvd
    user --- removeDvd
    user --- viewCart
    user --- searchTitle
```

| Ca sử dụng | Thao tác trong mã | Kết quả |
| --- | --- | --- |
| Thêm DVD | `cart.add_dvd(dvd)` | Khi thêm thành công, DVD xuất hiện cuối giỏ. |
| Bỏ DVD | `cart.remove_dvd(dvd)` | Nếu DVD có trong giỏ, chương trình bỏ đĩa đó. Nếu không tìm thấy, giỏ giữ nguyên. |
| Xem giỏ | `cart.print_cart()` | In từng DVD theo thứ tự và tổng tiền. Giỏ trống chỉ in `The cart is empty`. |
| Tìm theo tiêu đề | `search_by_title(cart.items, keyword)` | Trả về danh sách DVD có tiêu đề chứa từ khóa theo thứ tự ban đầu. Nếu không có kết quả, trả về `[]`. |

## Ví dụ tìm DVD

Chạy đoạn mã sau trong Python từ thư mục gốc của repo.

```python
from aims.dvd import DigitalVideoDisc
from aims.search import search_by_title

items = [DigitalVideoDisc("The Lion King"), DigitalVideoDisc("Aladdin")]
matches = search_by_title(items, "Lion")
print([dvd.title for dvd in matches])
```

Kết quả là `['The Lion King']`. Trong phiên bản Lab 02, `lion` viết thường cho kết quả `[]` vì phép tìm kiếm còn phân biệt chữ hoa và chữ thường.
