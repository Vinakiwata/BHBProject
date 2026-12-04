#!/usr/bin/env python3
"""
Kênh liên lạc Tập đoàn – Telegram
Chỉ dùng thư viện có sẵn của Python 3.8+ (không cần cài thêm gì).

Cách dùng:
  python3 tapdoan_telegram.py tim-id                  # Bước 4: tìm chat_id và id các topic
  python3 tapdoan_telegram.py thu                     # Bước 6: gửi thử các loại thông báo
  python3 tapdoan_telegram.py lang-nghe               # Bước 7: nhận nút bấm Duyệt/Từ chối và lệnh /giaoviec

Cấu hình (đặt biến môi trường, KHÔNG ghi token vào file):
  Windows (PowerShell):  $env:TELEGRAM_BOT_TOKEN="123456:ABC..."
  macOS/Linux:           export TELEGRAM_BOT_TOKEN="123456:ABC..."
"""

import json
import os
import sys
import time
import urllib.parse
import urllib.request

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tapdoan_config.json")  # copy từ tapdoan_config.example.json

# Mẫu cấu hình – chạy "tim-id" rồi điền số thật vào tapdoan_config.json
CONFIG_MAU = {
    "chat_id": -1001234567890,
    "topics": {
        "chi_dao": 2,
        "cho_duyet": 3,
        "canh_bao": 4,
        "tai_chinh": 5,
        "dk_kien_truc": 6,
        "dk_xay_dung": 7,
        "dk_truyen_thong": 8,
    },
}

BIEU_TUONG = {
    "can_duyet": "🔴 CẦN DUYỆT",
    "canh_bao": "🟠 CẢNH BÁO",
    "hoan_thanh": "🟢 HOÀN THÀNH",
    "bao_cao": "📊 BÁO CÁO",
}


# ---------------------------------------------------------------- Gọi API
def api(method, **params):
    if not TOKEN:
        sys.exit("Chưa đặt TELEGRAM_BOT_TOKEN. Xem Bước 5 trong hướng dẫn.")
    url = f"https://api.telegram.org/bot{TOKEN}/{method}"
    data = {k: (json.dumps(v) if isinstance(v, (dict, list)) else v)
            for k, v in params.items() if v is not None}
    req = urllib.request.Request(url, data=urllib.parse.urlencode(data).encode())
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            kq = json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        kq = json.loads(e.read().decode())
    if not kq.get("ok"):
        raise RuntimeError(f"Telegram báo lỗi ở {method}: {kq.get('description')}")
    return kq["result"]


def doc_config():
    if not os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(CONFIG_MAU, f, ensure_ascii=False, indent=2)
        sys.exit(f"Đã tạo file mẫu {CONFIG_FILE}. Hãy điền chat_id và id topic thật rồi chạy lại.")
    with open(CONFIG_FILE, encoding="utf-8") as f:
        return json.load(f)


# ---------------------------------------------------------------- Gửi thông báo
def gui_thong_bao(loai, topic, tieu_de, noi_dung, ma_viec=None, im_lang=None):
    """
    loai:   can_duyet | canh_bao | hoan_thanh | bao_cao
    topic:  khoá trong config["topics"], ví dụ "dk_xay_dung"
    ma_viec: bắt buộc với loai="can_duyet" (dùng để biết bấm nút cho việc nào)
    """
    cfg = doc_config()
    if im_lang is None:
        im_lang = loai in ("hoan_thanh", "bao_cao")   # chỉ việc gấp mới kêu chuông
    van_ban = f"<b>{BIEU_TUONG[loai]}</b> · {tieu_de}\n{noi_dung}"
    nut = None
    if loai == "can_duyet":
        if not ma_viec:
            raise ValueError("Thông báo cần duyệt phải có ma_viec")
        nut = {"inline_keyboard": [[
            {"text": "✅ Duyệt", "callback_data": f"duyet:{ma_viec}"},
            {"text": "❌ Từ chối", "callback_data": f"tuchoi:{ma_viec}"},
            {"text": "💬 Hỏi thêm", "callback_data": f"hoi:{ma_viec}"},
        ]]}
    return api("sendMessage",
               chat_id=cfg["chat_id"],
               message_thread_id=cfg["topics"].get(topic),
               text=van_ban,
               parse_mode="HTML",
               disable_notification=im_lang,
               reply_markup=nut)


# ---------------------------------------------------------------- Các lệnh
def tim_id():
    print("Đang đọc tin nhắn gần đây mà bot nhận được...\n")
    api("deleteWebhook")
    thay = {}
    for u in api("getUpdates"):
        msg = u.get("message") or u.get("channel_post") or {}
        chat = msg.get("chat")
        if not chat:
            continue
        khoa = (chat["id"], msg.get("message_thread_id"))
        if khoa in thay:
            continue
        ten_topic = (msg.get("reply_to_message", {}).get("forum_topic_created", {}).get("name")
                     or msg.get("forum_topic_created", {}).get("name") or "")
        thay[khoa] = True
        print(f"Nhóm: {chat.get('title', chat.get('first_name'))!s:25} chat_id = {chat['id']}"
              f"   topic_id = {msg.get('message_thread_id')}  {ten_topic}  | tin: {msg.get('text', '')[:30]}")
    if not thay:
        print("Không thấy tin nào. Hãy nhắn 1 câu bất kỳ vào TỪNG topic trong nhóm rồi chạy lại.")


def gui_thu():
    gui_thong_bao("hoan_thanh", "dk_kien_truc", "Đặc khu Quy hoạch kiến trúc",
                  "Hoàn thành phương án ý tưởng Nhà phố A.")
    gui_thong_bao("canh_bao", "canh_bao", "Ban Tài chính",
                  "Đặc khu Truyền thông đã dùng 82% ngân sách token tháng 12.")
    gui_thong_bao("can_duyet", "cho_duyet", "Đặc khu Xây dựng",
                  "Dự toán Nhà phố A: 2,4 tỷ (vượt 8% ngân sách)\n"
                  "Người đề xuất: Tổ Dự toán · Đã qua Ban Kiểm soát",
                  ma_viec="XD-0001")
    gui_thong_bao("bao_cao", "chi_dao", "Tổng kết ngày",
                  "3 việc xong · 1 chờ duyệt · 0 lỗi")
    print("Đã gửi 4 thông báo thử. Mở Telegram để xem.")


def xu_ly_nut(cq, cfg):
    hanh_dong, ma_viec = cq["data"].split(":", 1)
    nguoi = cq["from"].get("first_name", "")
    nhan = {"duyet": "✅ ĐÃ DUYỆT", "tuchoi": "❌ ĐÃ TỪ CHỐI", "hoi": "💬 CẦN HỎI THÊM"}[hanh_dong]
    api("answerCallbackQuery", callback_query_id=cq["id"], text=nhan)
    msg = cq["message"]
    api("editMessageText", chat_id=msg["chat"]["id"], message_id=msg["message_id"],
        text=f"{msg.get('text', '')}\n\n{nhan} bởi {nguoi}")
    # TODO: chỗ này báo kết quả cho agent Tổng điều phối (gọi API / ghi file / hàng đợi)
    print(f"[Quyết định] {ma_viec}: {hanh_dong} ({nguoi})")


def xu_ly_lenh(msg, cfg):
    van_ban = msg.get("text", "")
    if van_ban.startswith("/giaoviec"):
        phan = van_ban.split(maxsplit=1)          # bỏ "/giaoviec" hoặc "/giaoviec@TenBot"
        noi_dung = phan[1].strip() if len(phan) > 1 else ""
        if not noi_dung:
            tra_loi = "Cú pháp: /giaoviec <Đặc khu>: <nội dung việc>"
        else:
            # TODO: chuyển noi_dung cho agent Tổng điều phối
            tra_loi = f"📌 Tổng điều phối đã nhận lệnh:\n{noi_dung}"
            print(f"[Lệnh mới] {noi_dung}")
        api("sendMessage", chat_id=msg["chat"]["id"],
            message_thread_id=msg.get("message_thread_id"),
            reply_to_message_id=msg["message_id"], text=tra_loi)


def lang_nghe():
    cfg = doc_config()
    chu_tich_id = cfg.get("chu_tich_user_id")  # nếu có: chỉ chấp nhận nút bấm/lệnh của bạn
    api("deleteWebhook")
    print("Đang lắng nghe... (Ctrl+C để dừng)")
    offset = None
    while True:
        try:
            for u in api("getUpdates", offset=offset, timeout=30):
                offset = u["update_id"] + 1
                nguon = (u.get("callback_query") or u.get("message") or {}).get("from", {})
                if chu_tich_id and nguon.get("id") != chu_tich_id:
                    continue
                if "callback_query" in u:
                    xu_ly_nut(u["callback_query"], cfg)
                elif "message" in u:
                    xu_ly_lenh(u["message"], cfg)
        except KeyboardInterrupt:
            break
        except Exception as e:
            print("Lỗi:", e)
            time.sleep(5)


if __name__ == "__main__":
    lenh = sys.argv[1] if len(sys.argv) > 1 else ""
    {"tim-id": tim_id, "thu": gui_thu, "lang-nghe": lang_nghe}.get(
        lenh, lambda: print(__doc__))()
