# Lab 03 – Sửa lỗi, xử lý xung đột và hoàn tác

## 1. Merge base là gì?

Merge base là tổ tiên chung tốt nhất của hai commit. Một tổ tiên chung được xem là tốt nhất khi không có tổ tiên chung nào khác là hậu duệ của nó. Khi hợp nhất ba chiều, Git so sánh từng nhánh với mốc chung để xác định phần mỗi bên đã thay đổi.

Trong bài này, hai nhánh thông báo cùng tách từ `b764dfc`. Có thể kiểm tra lại bằng mã commit ngay cả khi các nhánh tính năng đã được xóa.

```bash
git merge-base a18c863 86b8905
```

Lệnh trả về mã bắt đầu bằng `b764dfc`. So với mốc đó, hai bên sửa cùng dòng trong `Cart.add_dvd()`.

| Phiên bản | Thông báo khi thêm The Lion King |
| --- | --- |
| Mốc chung `b764dfc` | `The disc has been added` |
| Dev 1 sau [PR #10](https://github.com/TienDatDao/it3180-202416155-aims/pull/10) | `Đã thêm đĩa vào giỏ hàng` |
| Dev 2 tại `a18c863` | `The disc 'The Lion King' has been added` |
| Sau khi giải quyết xung đột trong [PR #11](https://github.com/TienDatDao/it3180-202416155-aims/pull/11) | `Đã thêm đĩa 'The Lion King' vào giỏ hàng` |

Git không thể tự chọn giữa hai cách viết. Khi merge `origin/master` vào nhánh của Dev 2, cần giữ lời nhắn tiếng Việt, chèn `dvd.title`, xóa dấu xung đột rồi chạy lại kiểm thử. Thực hành lại bằng rebase trên một nhánh cục bộ cho cùng nội dung sau khi giải quyết xung đột.

## 2. Vì sao dùng revert trên `master` và `release/*`?

Các thành viên có thể đã tạo nhánh từ một commit trên `master`, hoặc đã dùng một phiên bản trên `release/*` để nộp bài. Nếu di chuyển nhánh chung về quá khứ bằng reset rồi ép cập nhật lên máy chủ, lịch sử trên máy các thành viên có thể lệch nhau. Người kiểm tra cũng khó lần lại lý do thay đổi.

`git revert` tạo thay đổi đảo ngược và giữ nguyên lịch sử đã chia sẻ. Nhóm có thể kiểm tra phần đảo ngược, chạy test và hợp nhất qua PR như mọi thay đổi khác.

Trong [PR #12](https://github.com/TienDatDao/it3180-202416155-aims/pull/12), lệnh `git revert -m 1 --no-commit 06fb9c2` chọn cha thứ nhất `86b8905` của merge commit làm mốc. Sau khi kiểm tra và commit, thông báo trở về `Đã thêm đĩa vào giỏ hàng`. Kết quả giữ nguyên phần tiếng Việt của PR #10. Tên đĩa vẫn xuất hiện trong danh sách do `print_cart()` in ra.

## Bằng chứng kiểm thử và hoàn tác

- [Issue #6](https://github.com/TienDatDao/it3180-202416155-aims/issues/6) được tái hiện tại `bc17fc7`. DVD thứ 21 vẫn được nhận. Commit `468b3fb` sửa điều kiện giới hạn và [PR #7](https://github.com/TienDatDao/it3180-202416155-aims/pull/7) đóng Issue khi merge vào `master`.
- [PR #8](https://github.com/TienDatDao/it3180-202416155-aims/pull/8) sửa công thức trên `feature/discount` trước khi [PR #9](https://github.com/TienDatDao/it3180-202416155-aims/pull/9) đưa tính năng về `master`. Tổng 100 giảm 20% còn 80. Tỷ lệ ngoài khoảng 0–100% gây `ValueError`.
- Trên nhánh cục bộ `topic/undo-practice`, `reset --soft` giữ tệp thử ở staging. `reset --mixed` đưa tệp mới về trạng thái chưa được theo dõi. `reset --hard` bỏ tệp thử đã commit khi đưa nhánh về mốc trước đó. Dùng `git reflog` tìm lại commit và `git merge --ff-only` để khôi phục tệp trong thư mục thực hành riêng.
