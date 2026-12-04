---
name: bao-cao-ngay
description: Tổng hợp báo cáo ngày của tập đoàn cho Chủ tịch - việc xong, việc đang làm, việc chờ duyệt, trễ hạn, cảnh báo, chi phí AI. Dùng cuối ngày, khi Chủ tịch hỏi tình hình, hoặc Chủ tịch gõ /bao-cao-ngay.
---

# Báo cáo ngày

## 1. Báo cáo của từng đặc khu
Với mỗi thư mục trong `dac-khu/`: gọi subagent `van-hanh-<ma>` của đặc khu đó. Agent này ghi `bao-cao/<hôm nay>.md` theo mẫu chung, có KPI. Commit mọi việc bàn giao trong ngày trước khi gọi, vì agent đếm bằng `git log`.

Chỉ khi đặc khu chưa có agent `van-hanh-<ma>`, Tổng điều phối mới tự ghi theo mẫu tối thiểu:

```markdown
---
ngay: YYYY-MM-DD
---
- Xong hôm nay: <n> việc (<mã>)
- Đang làm: <n> · Chờ nhận: <n>
- Trễ hạn: <mã và lý do, hoặc "không có">
- Vướng mắc: <cần ai làm gì>
```

"Xong hôm nay" là các việc trong `ban-giao/` được chuyển vào trong ngày. Xem bằng `git log --since=midnight --name-status -- dac-khu/<thu-muc>/ban-giao/`.

## 2. Chi phí
Gọi subagent `ban-tai-chinh` để cập nhật `da_dung` từ sổ chi phí và nêu cảnh báo nếu có.

## 3. Báo cáo văn phòng
Ghi `van-phong/bao-cao/<YYYY-MM-DD>.md`:

```markdown
# Báo cáo ngày YYYY-MM-DD

## Cần Chủ tịch
- <n> phiếu chờ duyệt: <mã – tiêu đề>

## Kết quả hôm nay
- <đặc khu>: <việc đã bàn giao>

## Trễ hạn và vướng mắc
- ...

## Chi phí AI tháng
| Đơn vị | Đã dùng | Hạn mức | % |
|---|---|---|---|

## Ngày mai
- <tối đa 3 việc ưu tiên>
```

## 4. Gửi
- Commit `Báo cáo ngày <ngày>`, rồi `git push`.
- Trả lời Chủ tịch bằng phần "Cần Chủ tịch" và "Trễ hạn và vướng mắc". Phần còn lại xem trong file.
