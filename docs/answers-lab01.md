# Lab 01 – Thiết lập môi trường và Refactor flow

## 1. Vì sao dùng `git mv`?

`git mv cart.py aims/cart.py` chuyển tệp vào thư mục `aims/` và đưa cả việc xóa đường dẫn cũ lẫn thêm đường dẫn mới vào staging. Nếu chuyển bằng trình quản lý tệp, ta phải tự đưa các thay đổi đó vào staging.

Git nhận diện việc đổi tên khi so sánh nội dung giữa các phiên bản. Trong bài này, commit di chuyển giữ nguyên nội dung của `cart.py` và `dvd.py`, nên Git nhận ra hai tệp với độ tương đồng 100%. Lệnh `git log --oneline --follow -- aims/cart.py` cho thấy cả commit chuyển tệp lẫn commit thêm mã nguồn ban đầu.

## 2. Nhánh `release/lab01` có phải là baseline không?

Có. Trong quy trình của học phần, `release/lab01` lưu mốc mã nguồn đã được kiểm tra và chốt để nộp Lab 01. Lúc tạo nhánh, `git rev-parse origin/master origin/release/lab01` phải trả về hai mã commit giống nhau.

Khi nhóm phát triển tiếp trên `master`, bản nộp Lab 01 vẫn giữ nguyên. Nếu cần sửa bài đã nộp, nhóm đưa bản vá vào nhánh release qua Pull Request. Vì đầu nhánh có thể thay đổi sau khi vá, ta dùng mã commit hoặc tag để xác định chính xác phiên bản ở một thời điểm.

## 3. Vì sao vẫn dùng Pull Request khi làm một mình?

Pull Request giúp tách công việc đang làm khỏi phiên bản ổn định trên `master`. Trước khi hợp nhất, người viết có thể xem lại phần thay đổi, kiểm tra tệp thừa và ghi kết quả chạy thử. Lịch sử PR cũng lưu lý do thay đổi và cách kiểm thử để đối chiếu với kế hoạch sprint.

Ví dụ, khi chuyển hai tệp vào `aims/`, cần kiểm tra cả đường dẫn import trong `main.py`. Chạy `python main.py` trước và sau khi chuyển đều cho dòng cuối `Total cost: 63.89 $`.

## Câu hỏi nhanh – Phạm vi cấu hình Git

`git config --global` thường lưu cấu hình của người dùng trong `~/.gitconfig` và áp dụng cho các repo của người đó. `git config --local` lưu trong `.git/config` của repo hiện tại. Khi cùng một khóa có giá trị ở cả hai nơi, cấu hình local được ưu tiên. Có thể dùng `git config --list --show-origin` để kiểm tra nguồn của từng giá trị.
