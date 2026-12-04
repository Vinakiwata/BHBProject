# Kết nối Telegram – Kênh liên lạc tập đoàn

Trạng thái (2026-12-04): **tạm hoãn.** Tài khoản Telegram của Chủ tịch đang bị giới hạn spam nên @BotFather không cho tạo bot. Đã gửi khiếu nại qua @SpamBot ngày 2026-12-04, đang chờ kết quả.

Code: [`tools/telegram/tapdoan_telegram.py`](../tools/telegram/tapdoan_telegram.py) (chỉ dùng thư viện có sẵn của Python 3.8+). Chưa được chạy thử với Telegram thật.

## Thiết kế

- **1 bot "Văn phòng Chủ tịch":** chỉ Tổng điều phối nhắn qua bot. Agent không nhắn thẳng cho Chủ tịch.
- **1 nhóm "Tập đoàn" có Topics:** 📌 Chỉ đạo · ✅ Chờ duyệt · 🚨 Cảnh báo · 💰 Tài chính · 🏛 ĐK Kiến trúc · 🏗 ĐK Xây dựng · 📣 ĐK Truyền thông.

| Loại | Khi nào gửi | Âm báo |
|---|---|---|
| 🔴 Cần duyệt | Việc vượt quyền của agent | Có, kèm nút Duyệt / Từ chối / Hỏi thêm |
| 🟠 Cảnh báo | Lỗi, trễ hạn, vượt 80% ngân sách | Có |
| 🟢 Hoàn thành | Một nhiệm vụ đã xong, kèm link sản phẩm | Không |
| 📊 Báo cáo | Tóm tắt cuối ngày 18:00, cuối tuần | Không |

Luồng hai chiều: bấm nút trên Telegram → kết quả về Tổng điều phối → xuống đặc khu. Lệnh mới: `/giaoviec <Đặc khu>: <nội dung>` trong topic Chỉ đạo.

Khi triển khai trên Claude Code, bot chỉ cần theo dõi thư mục `van-phong/cho-duyet/`.

## Các bước cài đặt

### Phần A – Trên Telegram

1. **Tạo bot:** nhắn @BotFather (có tích xanh) → `/newbot` → đặt tên hiển thị → đặt username kết thúc bằng `bot` → nhận **token**.
   - Giữ token bí mật, không dán vào chat, không đưa lên GitHub. Lộ token thì dùng `/revoke`.
   - Tùy chọn: `/setuserpic`, `/setdescription`, `/setcommands` (`giaoviec - Giao việc cho Tổng điều phối`).
2. **Tạo nhóm có Topics:** tạo nhóm `Tập đoàn`, thêm bot, bật Chủ đề (Topics), tạo 7 topic như trên.
3. **Cho bot làm admin:** bật quyền Quản lý chủ đề và Gửi tin nhắn.

### Phần B – Trên máy tính

4. Cài Python 3 (Windows: tích "Add Python to PATH").
5. Đặt token vào biến môi trường (chỉ trong cửa sổ terminal đang mở):
   - PowerShell: `$env:TELEGRAM_BOT_TOKEN="..."`
   - macOS/Linux: `export TELEGRAM_BOT_TOKEN="..."`
6. Nhắn 1 câu vào từng topic, rồi:
   - `python3 tapdoan_telegram.py tim-id` → lấy `chat_id` (dạng `-100...`) và `topic_id`.
   - Chép `tapdoan_config.example.json` thành `tapdoan_config.json`, điền số thật.
   - `python3 tapdoan_telegram.py thu` → nhóm nhận 4 thông báo mẫu.
7. `python3 tapdoan_telegram.py lang-nghe` → nhận nút bấm và lệnh `/giaoviec`.
   - Chỉ cho Chủ tịch bấm duyệt: lấy ID qua @userinfobot, thêm `"chu_tich_user_id": <số>` vào config.

Muốn chạy 24/7 thì đưa script lên một máy chủ nhỏ (VPS).

## Xử lý khi bị giới hạn spam

Lỗi gặp phải: *"Unfortunately, you cannot create new bots at this time…"*

1. Nhắn @SpamBot → Start. Nếu có ngày hết hạn thì chờ. Nếu không có hạn thì khiếu nại:
   "This is a mistake" → "Yes" → trả lời thật câu hỏi về quảng cáo/spam → làm CAPTCHA → mô tả trường hợp.
2. Không gửi khiếu nại lặp lại. Kiểm tra lại bằng `/start` ở @SpamBot sau 1–2 ngày.
3. Đường tắt: nhờ người có tài khoản bình thường tạo bot và gửi token riêng. Sau này có thể chuyển quyền sở hữu qua @BotFather → `/mybots` → Transfer Ownership (cần bật xác minh 2 bước).

Trong lúc bị giới hạn: vẫn tạo nhóm/topic được; không tạo bot được và không thêm người chưa lưu số mình vào nhóm được.
