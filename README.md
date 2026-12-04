# BHBProject – Tập đoàn Đặc khu AI

Tập đoàn vận hành bằng AI agent trên Claude Code. Chủ tịch đứng đầu. Bên dưới là các **đặc khu**, mỗi đặc khu sản xuất một nhóm lĩnh vực và có đủ các bộ phận.

Repo này lưu toàn bộ quy trình, nội dung và code của dự án.

## Mục lục

| Tài liệu | Nội dung |
|---|---|
| [docs/01-thiet-ke-tap-doan-vong-2.md](docs/01-thiet-ke-tap-doan-vong-2.md) | Thiết kế tập đoàn: cơ cấu, quyền hạn, 3 đặc khu đầu, quy trình, triển khai trên Claude Code, lộ trình |
| [docs/02-ket-noi-telegram.md](docs/02-ket-noi-telegram.md) | Kênh thông báo Telegram: thiết kế, các bước cài đặt, xử lý khi bị giới hạn spam |
| [docs/03-giao-dien-chu-tich.md](docs/03-giao-dien-chu-tich.md) | Giao diện Chủ tịch: cách chạy, các màn hình, định dạng file dữ liệu agent phải ghi |
| [docs/04-van-hanh-hang-ngay.md](docs/04-van-hanh-hang-ngay.md) | Vận hành hằng ngày: mở Claude Code, các lệnh /bat-dau-phien, /giao-viec, /bao-cao-ngay, chi phí, GitHub |
| [docs/nhat-ky-quyet-dinh.md](docs/nhat-ky-quyet-dinh.md) | Các quyết định đã chốt, theo ngày |
| [templates/hien-chuong-mau.md](templates/hien-chuong-mau.md) | Mẫu Hiến chương đặc khu (đầu vào của công cụ tạo đặc khu) |
| [tools/telegram/](tools/telegram/) | Script Python gửi thông báo và nhận duyệt qua Telegram |
| [ui/](ui/) | Giao diện Chủ tịch (xem, tổng duyệt, giao việc) + dữ liệu mẫu |
| [CLAUDE.md](CLAUDE.md), [.claude/](.claude/) | Luật tập đoàn (Tổng điều phối), 4 ban (subagent), 4 quy trình (skill) |
| `van-phong/`, `du-an/`, `dac-khu/`, `hop-dong-noi-bo/` | Dữ liệu thật của tập đoàn |

## Giao diện Chủ tịch

**Trên Claude (web, điện thoại):** [Văn phòng Chủ tịch](https://claude.ai/artifact/QJvEJCV8G6Xo19FRVADWiC). Bấm duyệt, giao việc ở đó; nhắn Claude "đồng bộ" để ghi vào repo (skill `dong-bo-claude`).

**Trên máy tính, chạy từ repo:**

```bash
python3 ui/chu_tich.py --mau   # xem thử với dữ liệu mẫu
python3 ui/chu_tich.py         # dữ liệu thật của tập đoàn
```

## Trạng thái hiện tại (2026-12-04)

- Thiết kế vòng 2: xong.
- Giao diện Chủ tịch: xong bản đầu, chạy được với dữ liệu mẫu.
- Bước 1 – Khung tập đoàn: xong (CLAUDE.md, 4 ban, 4 skill, thư mục dữ liệu).
- Bước 2 – Đặc khu Quy hoạch kiến trúc: **chờ Chủ tịch duyệt phiếu PD-001**.
- Telegram: tạm hoãn, chờ @SpamBot gỡ giới hạn tài khoản.

## Bước tiếp theo

1. Chủ tịch mở giao diện (`python3 ui/chu_tich.py`), đọc và duyệt phiếu PD-001. Ghi vào ô ghi chú dự án nội bộ đầu tiên muốn chạy thử.
2. Mở Claude Code trong repo, gõ `/bat-dau-phien`. Tổng điều phối sẽ thi hành: Ban Hạ tầng AI dựng Đặc khu Quy hoạch kiến trúc.

## Bảo mật

Không commit token, mật khẩu hay file `tools/telegram/tapdoan_config.json` (đã có trong `.gitignore`).
