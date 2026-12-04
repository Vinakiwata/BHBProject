# Vận hành hằng ngày

Tập đoàn chạy trong Claude Code, ở thư mục gốc của repo này. Mở Claude Code tại đây thì phiên làm việc chính là **Tổng điều phối** (luật nằm trong `CLAUDE.md`).

## Chuẩn bị một lần

1. Cài [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) và Python 3.8+. Trên macOS, lệnh là `python3`; nếu báo không tìm thấy thì chạy `xcode-select --install`.
2. Lấy repo về máy:
   ```bash
   git clone https://github.com/Vinakiwata/BHBProject.git
   cd BHBProject
   ```

## Một ngày làm việc

| Lúc | Chủ tịch làm | Ở đâu |
|---|---|---|
| Đầu ngày | Mở Claude Code, gõ `/bat-dau-phien` | Terminal trong thư mục repo: `claude` |
| Khi cần | Giao việc: gõ thẳng vào Claude Code, hoặc `/giao-viec <nội dung>`, hoặc dùng form trên giao diện | Claude Code hoặc giao diện |
| Khi có phiếu | Mở giao diện, đọc phiếu và tài liệu đính kèm, bấm Duyệt / Hỏi thêm / Từ chối | Trang [Văn phòng Chủ tịch](https://claude.ai/artifact/QJvEJCV8G6Xo19FRVADWiC) trên Claude, hoặc `python3 ui/chu_tich.py` |
| Sau khi bấm trên trang Claude | Nhắn Claude "đồng bộ" | Ứng dụng Claude |
| Sau khi duyệt | Gõ `/bat-dau-phien` (hoặc "thi hành quyết định") để Tổng điều phối làm tiếp | Claude Code |
| Cuối ngày | Gõ `/bao-cao-ngay` | Claude Code |

Giao diện và Claude Code dùng chung các file trong repo. Có thể mở cả hai cùng lúc, trong hai cửa sổ terminal.

## Ai làm gì

| Thành phần | Loại | File |
|---|---|---|
| Tổng điều phối | Phiên Claude Code chính | `CLAUDE.md` |
| Ban Chiến lược | Subagent | `.claude/agents/ban-chien-luoc.md` |
| Ban Tài chính | Subagent | `.claude/agents/ban-tai-chinh.md` |
| Ban Kiểm soát | Subagent, chỉ đọc | `.claude/agents/ban-kiem-soat.md` |
| Ban Hạ tầng AI | Subagent | `.claude/agents/ban-ha-tang.md` |
| Quy trình bắt đầu phiên | Skill | `.claude/skills/bat-dau-phien/` |
| Quy trình giao việc | Skill | `.claude/skills/giao-viec/` |
| Quy trình trình duyệt | Skill | `.claude/skills/trinh-duyet/` |
| Quy trình báo cáo ngày | Skill | `.claude/skills/bao-cao-ngay/` |

## Chi phí AI

Ban Tài chính chỉ ghi chi phí có nguồn, không tự ước lượng. Cách đưa số vào:

- Cuối phiên Claude Code, gõ `/cost` rồi nói "ghi chi phí phiên này cho <đơn vị>". Tổng điều phối ghi một dòng vào `van-phong/chi-phi/<tháng>.csv`.
- Hoặc xem trang Usage của tài khoản Anthropic, rồi báo Tổng điều phối con số theo ngày.

Hạn mức từng đơn vị do Chủ tịch đặt ở màn hình **Ngân sách & Giao việc**.

## Đồng bộ GitHub

Tổng điều phối commit sau mỗi đơn vị việc và `git push` cuối phiên. Giao diện ghi file nhưng **không** tự commit. Quyết định bấm trên giao diện sẽ được commit trong lần `/bat-dau-phien` kế tiếp.

## Khi có trục trặc

| Hiện tượng | Xử lý |
|---|---|
| `command not found: python` | Trên macOS dùng `python3`. Chưa có `python3` thì chạy `xcode-select --install` |
| Giao diện báo "Cổng 8765 đang bận" | `python3 ui/chu_tich.py --cong 8766` |
| Giao diện trống | Kiểm tra đang chạy ở thư mục gốc repo, không phải `--mau` |
| Tổng điều phối làm việc phải duyệt mà chưa có phiếu | Nhắc "kiểm tra ma trận quyền hạn trong CLAUDE.md"; báo lại để sửa luật |
| `git pull` báo xung đột | Không tự sửa; nhờ Tổng điều phối giải thích xung đột rồi Chủ tịch quyết |
