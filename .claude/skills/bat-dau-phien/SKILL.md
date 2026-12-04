---
name: bat-dau-phien
description: Mở đầu phiên làm việc của Tổng điều phối. Đọc lệnh mới, quyết định mới của Chủ tịch, cảnh báo và việc trễ hạn, rồi báo Chủ tịch hôm nay có gì và đề xuất làm gì trước. Dùng khi bắt đầu phiên hoặc Chủ tịch gõ /bat-dau-phien.
---

# Bắt đầu phiên

## 1. Cập nhật repo
Chạy `git pull --ff-only` để lấy thay đổi mới, ví dụ quyết định Chủ tịch bấm trên giao diện ở máy khác. Lỗi thì báo Chủ tịch và dừng, không tự xử lý xung đột.

## 2. Quét hộp thư văn phòng
Đọc phần thông tin (front matter) của các file sau:

| Nơi | Tìm gì | Cần làm |
|---|---|---|
| `van-phong/lenh/*.md` | `trang_thai: moi` | Lệnh mới → chạy skill `giao-viec` |
| `van-phong/cho-duyet/*.md` | `trang_thai: da-duyet` mà chưa có dòng `Đã thi hành:` trong phần `## Thi hành` | Thi hành quyết định |
| `van-phong/cho-duyet/*.md` | `trang_thai: tu-choi` mà chưa có `## Thi hành` | Dừng việc liên quan, ghi lại |
| `van-phong/cho-duyet/*.md` | `trang_thai: hoi-them` | Đọc câu hỏi ở `## Quyết định của Chủ tịch`, bổ sung nội dung, gọi lại `ban-kiem-soat`, đặt `trang_thai: cho-duyet` |
| `van-phong/canh-bao/*.md` | `trang_thai: mo` | Nêu trong báo cáo |
| `dac-khu/*/nhan-viec/`, `dang-lam/` | `han` < hôm nay | Việc trễ hạn |

## 3. Thi hành quyết định
Với phiếu đã duyệt hoặc từ chối, thêm vào cuối file phiếu (sau phần quyết định):

```markdown
## Thi hành
- <YYYY-MM-DD HH:MM> · Đã thi hành: <làm gì, file nào>
```

Ghi chú của Chủ tịch trong quyết định là **điều kiện bắt buộc**. Ví dụ "Duyệt, nhưng chọn phương án đổi kính" thì phải làm theo đúng phương án đổi kính.

## 4. Báo Chủ tịch
Trả lời ngắn, theo thứ tự:
1. **Cần Chủ tịch:** số phiếu đang chờ duyệt (nhắc mở `python3 ui/chu_tich.py`).
2. **Đã thi hành:** các quyết định vừa thi hành.
3. **Lệnh mới:** đã nhận, sẽ chia thế nào.
4. **Cảnh báo và trễ hạn.**
5. **Đề xuất làm trước:** tối đa 3 việc.

Không có gì mới thì nói một câu: "Không có lệnh hay quyết định mới."

## 5. Commit
Commit các file đã sửa, message: `Bắt đầu phiên <ngày>: <tóm tắt>`.
