# BHBProject – Tập đoàn Đặc khu AI

Tập đoàn vận hành bằng AI agent trên Claude Code. Chủ tịch đứng đầu. Bên dưới là các **đặc khu**, mỗi đặc khu sản xuất một nhóm lĩnh vực và có đủ các bộ phận.

Repo này lưu toàn bộ quy trình, nội dung và code của dự án.

## Mục lục

| Tài liệu | Nội dung |
|---|---|
| [docs/01-thiet-ke-tap-doan-vong-2.md](docs/01-thiet-ke-tap-doan-vong-2.md) | Thiết kế tập đoàn: cơ cấu, quyền hạn, 3 đặc khu đầu, quy trình, triển khai trên Claude Code, lộ trình |
| [docs/02-ket-noi-telegram.md](docs/02-ket-noi-telegram.md) | Kênh thông báo Telegram: thiết kế, các bước cài đặt, xử lý khi bị giới hạn spam |
| [docs/03-giao-dien-chu-tich.md](docs/03-giao-dien-chu-tich.md) | Giao diện Chủ tịch: cách chạy, các màn hình, định dạng file dữ liệu agent phải ghi |
| [docs/nhat-ky-quyet-dinh.md](docs/nhat-ky-quyet-dinh.md) | Các quyết định đã chốt, theo ngày |
| [templates/hien-chuong-mau.md](templates/hien-chuong-mau.md) | Mẫu Hiến chương đặc khu (đầu vào của công cụ tạo đặc khu) |
| [tools/telegram/](tools/telegram/) | Script Python gửi thông báo và nhận duyệt qua Telegram |
| [ui/](ui/) | Giao diện Chủ tịch (xem, tổng duyệt, giao việc) + dữ liệu mẫu |

## Giao diện Chủ tịch

```bash
python ui/chu_tich.py --mau   # xem thử với dữ liệu mẫu
python ui/chu_tich.py         # dữ liệu thật của tập đoàn
```

## Trạng thái hiện tại (2026-12-04)

- Thiết kế vòng 2: xong.
- Giao diện Chủ tịch: xong bản đầu, chạy được với dữ liệu mẫu.
- Giai đoạn 1 (3 đặc khu: Quy hoạch kiến trúc, Xây dựng, Truyền thông): chưa bắt đầu dựng.
- Telegram: tạm hoãn, chờ @SpamBot gỡ giới hạn tài khoản.

## Bước tiếp theo

1. Dựng khung tập đoàn trong repo: `CLAUDE.md` gốc, agent Tổng điều phối, 4 ban, skill giao-viec và trinh-duyet.
2. Chạy thử Đặc khu Quy hoạch kiến trúc với một dự án nội bộ nhỏ.

## Bảo mật

Không commit token, mật khẩu hay file `tools/telegram/tapdoan_config.json` (đã có trong `.gitignore`).
