# Lab 02 – Nhánh tính năng và Pull Request

## 1. Vì sao phải đồng bộ với master trước khi mở PR?

Khi hai nhánh cùng xuất phát từ một commit, mỗi nhánh có thể chạy đúng với mã cũ nhưng gặp lỗi khi ghép với thay đổi của nhánh kia. Đồng bộ trước khi mở PR giúp phát hiện xung đột, kiểm thử trên phiên bản mới và giúp người review tập trung vào phần thay đổi cần xét.

Trong bài này, hai nhánh tính năng cùng tách từ `0f94268`. Sau khi [PR #3](https://github.com/TienDatDao/it3180-202416155-aims/pull/3) thêm chức năng in giỏ, bản clone thứ hai chạy `git fetch origin` và `git merge origin/master` trên `feature/search-by-title`. Chạy lại chương trình cho thấy ba DVD và tổng tiền `63.89 $`. Phần so sánh của [PR #4](https://github.com/TienDatDao/it3180-202416155-aims/pull/4) khi đó chỉ còn tệp `aims/search.py`.

## 2. Khi nào không được rebase?

Theo quy ước của học phần, không rebase các commit đã chia sẻ, đặc biệt trên `master`, `release/*` hay nhánh mà người khác đang dùng làm gốc. Rebase phát lại các thay đổi trên một gốc mới, thường tạo ra các mã commit khác. Nếu thay lịch sử chung bằng lịch sử mới, bản sao và các nhánh của người khác có thể bị lệch.

Với nhánh đang dùng chung, có thể merge `origin/master` vào nhánh làm việc. Khi cần đảo một thay đổi đã tích hợp, dùng `git revert` qua PR. Thao tác **Rebase and merge** trên GitHub tạo các commit mới nối tiếp đầu nhánh đích và giữ nguyên các commit đã có trên nhánh đích.

## 3. Nhánh feature và topic khác nhau thế nào?

Cả hai đều là nhánh ngắn hạn, tách từ `master` và đưa kết quả về `master` qua PR. Tên nhánh cho biết mục đích công việc.

- `feature/*` bổ sung hành vi cho ứng dụng. Ví dụ, `feature/cart-print` in chi tiết giỏ hàng và `feature/search-by-title` tìm DVD theo tiêu đề.
- `topic/*` tập trung vào một chủ đề như quy trình hoặc tài liệu. Ví dụ, `topic/pr-template` chuẩn hóa mô tả PR và `topic/use-case-diagram` mô tả các ca sử dụng.

## So sánh ba cách hợp nhất

| Cách hợp nhất | Ví dụ trong Lab 02 | Dấu vết trên master |
| --- | --- | --- |
| Merge commit | `feature/cart-print` | Giữ các commit thêm hàm, gọi hàm và xử lý giỏ trống. Commit hợp nhất có hai cha. |
| Squash and merge | `feature/search-by-title` | Gộp thay đổi của nhánh thành một commit, không đưa commit đồng bộ vào lịch sử master. |
| Rebase and merge | `topic/use-case-diagram` | Đưa từng commit tài liệu lên đầu master theo thứ tự, không tạo commit hợp nhất hai cha. |

## Kiểm tra quy trình cá nhân

GitHub từ chối lần thử đẩy commit chưa có PR lên `master` với mã `GH006`. Ở chế độ cá nhân, repo yêu cầu PR và đặt số lượt duyệt bắt buộc bằng 0. Trên PR #3, phần tự rà soát phát hiện giỏ trống chỉ in tổng tiền. Sau khi sửa, giỏ trống in `The cart is empty`, còn giỏ có một DVD miễn phí vẫn in thông tin đĩa và tổng `0.00 $`.
