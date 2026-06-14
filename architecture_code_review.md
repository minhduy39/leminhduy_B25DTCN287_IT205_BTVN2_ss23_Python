PHẦN 1: PHÂN TÍCH VÀ THIẾT KẾ KIẾN TRÚC (ARCHITECTURE & CODE REVIEW)

1. Tác hại của việc sử dụng from datetime import *

Sử dụng cú pháp import * (wildcard import) là một lỗi bảo mật và tối ưu hóa phổ biến trong Python. Dưới đây là các tác hại cụ thể:

Ô nhiễm không gian tên (Namespace Pollution): Việc này tự động nạp tất cả các hàm và lớp của thư viện datetime vào file hiện tại, làm mất đi tính rõ ràng của mã nguồn (không rõ một hàm được gọi từ đâu).

Xung đột tên gọi (Name Collision): Nếu hệ thống có một biến toàn cục time = 120:

Kịch bản 1: Nếu import chạy SAU khi khai báo biến: Lớp datetime.time sẽ ghi đè lên biến số nguyên time, khiến phép toán time + 60 bị lỗi crash:
TypeError: unsupported operand type(s) for +: 'type' and 'int'.

Kịch bản 2: Nếu import chạy TRƯỚC khi khai báo biến: Biến số nguyên time = 120 sẽ ghi đè lên lớp của hệ thống. Khi gọi hàm khởi tạo thời gian time(...) từ nơi khác, chương trình sẽ sập với lỗi:
TypeError: 'int' object is not callable.

Khuyên dùng: Luôn import tường minh:

from datetime import datetime
Hoặc sử dụng bí danh
import datetime as dt


2. Giải pháp tạo thư mục lồng nhau an toàn trong thư viện os

Hàm tối ưu nhất để thay thế cho os.mkdir() là os.makedirs(path, exist_ok=True).

So sánh ưu việt vượt trội:

Tạo đệ quy (Recursive):

os.mkdir() chỉ tạo được thư mục cấp cuối (Ví dụ: báo lỗi FileNotFoundError nếu cố tạo media_vault/2026/video khi chưa có thư mục 2026).

os.makedirs() tự động quét và tạo toàn bộ các thư mục cha bị thiếu dọc đường dẫn.

Bẫy lỗi trùng lặp (Safe Execution):

os.mkdir() sẽ ném lỗi FileExistsError làm sập toàn bộ chương trình nếu thư mục đích đã tồn tại.

os.makedirs(..., exist_ok=True) tự động bỏ qua an toàn nếu thư mục đã có sẵn trên đĩa, không gây crash luồng xử lý.

3. Sơ đồ cấu trúc cây thư mục (Folder Tree) chuẩn hóa

Áp dụng nguyên lý đơn nhiệm (Single Responsibility Principle - SRP), dự án được phân rã thành cấu trúc Package/Module khoa học để dễ dàng quản lý và nâng cấp:

    BTVN02/
    ├── main.py                    # Luồng điều phối chính (Central Coordinator)
    │
    ├── storage/                   # Package quản lý I/O vật lý và phần cứng
    │   ├── __init__.py            # Khai báo Package 'storage'
    │   ├── disk_manager.py        # Xử lý tính toán không gian đĩa vật lý (Block size)
    │   └── io_helper.py           # Tác vụ hệ điều hành (Tạo thư mục đệ quy an toàn)
    │
    └── analytics/                 # Package xử lý logic nghiệp vụ dữ liệu
        ├── __init__.py            # Khai báo Package 'analytics'
        └── time_validator.py      # Parse, chuẩn hóa và bẫy lỗi ngày tháng upload


Lợi ích cốt lõi thu được:

Dễ mở rộng (Scalability): Thêm tính năng lưu trữ/phân tích mới chỉ cần bổ sung module độc lập vào đúng Package tương ứng mà không cần can thiệp hay làm ảnh hưởng tới luồng chạy chính tại main.py.

Dễ kiểm thử (Testability): Cho phép viết độc lập các bản Unit Test cho từng chức năng toán học hoặc xử lý chuỗi mà không cần khởi tạo hệ thống file vật lý.

Làm việc song song (Parallel Development): Nhiều lập trình viên có thể phát triển đồng thời trên các phân hệ khác nhau mà không lo xảy ra xung đột mã nguồn (Merge Conflict).
