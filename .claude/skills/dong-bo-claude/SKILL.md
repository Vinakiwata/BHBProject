---
name: dong-bo-claude
description: Đồng bộ hai chiều giữa repo và trang "Văn phòng Chủ tịch" trên Claude - ghi quyết định/lệnh/hạn mức Chủ tịch bấm trên trang vào repo, rồi đưa dữ liệu mới nhất của repo lên trang. Dùng khi Chủ tịch nhắn "đồng bộ", sau khi lập phiếu mới, hoặc cuối phiên. Chỉ chạy được trong phiên Claude có công cụ artifact (mcp__claude-artifacts__db_*).
---

# Đồng bộ với trang Văn phòng Chủ tịch trên Claude

- Trang: https://claude.ai/artifact/QJvEJCV8G6Xo19FRVADWiC
- Slug: `bcc2a30f-dca9-448c-98a9-0a3af91fbc59`
- Mã nguồn trang: `ui/claude/van-phong-chu-tich.html`
- Công cụ: `tools/dong-bo/dong_bo.py`

Không có công cụ `mcp__claude-artifacts__db_*` trong phiên (ví dụ Claude Code trên máy) thì dừng lại và báo Chủ tịch: "Đồng bộ trang Claude cần làm trong ứng dụng Claude."

## 1. Lấy yêu cầu của Chủ tịch
1. `git pull --ff-only`
2. `db_list` collection `yeu_cau` với slug trên. Mỗi doc có `loai` (`duyet` | `giao-viec` | `han-muc`), `luc`, và các trường của thao tác đó.
3. Không có doc nào thì sang bước 3.

## 2. Ghi vào repo
1. Ghi danh sách doc vào file tạm dạng `[{"id": "...", "data": {...}}, ...]`, rồi chạy `python3 tools/dong-bo/dong_bo.py ap-dung <file>`.
   Script dùng đúng các hàm của `ui/chu_tich.py`: đổi trạng thái phiếu, ghi `## Quyết định của Chủ tịch`, nhật ký duyệt, tạo lệnh, sửa hạn mức. Thời điểm lấy theo lúc Chủ tịch bấm.
2. Yêu cầu `ok: false`: báo Chủ tịch lý do. Không xóa doc đó; để Chủ tịch rút lại trên trang hoặc bảo cách xử lý.
3. Commit: `Đồng bộ từ trang Claude: <tóm tắt>` rồi `git push`.
4. `db_write` op `delete` các doc `yeu_cau/<id>` đã `ok: true` (mỗi op kèm `ifVersion` lấy từ `db_list`).
5. Có quyết định mới thì chạy tiếp phần **Thi hành quyết định** của skill `bat-dau-phien`.

## 3. Đưa dữ liệu repo lên trang
1. `db_list` các collection `phieu du_an dac_khu viec bao_cao lenh canh_bao tep chung`. Ghi `{"<collection>/<id>": version}` của mọi doc vào `phien.json`.
2. `python3 tools/dong-bo/dong_bo.py xuat --phien phien.json > ops.json`
3. `db_write` các op trong `ops.json`, tối đa 50 op mỗi lần, mỗi lần cách nhau 2 giây. Gửi đúng `data` và `ifVersion` như trong file. `chung/dong-bo` nằm cuối để trang biết dữ liệu đã đủ.
4. Lỗi xung đột phiên bản: làm lại từ bước 3.1.

## 4. Báo Chủ tịch
Một đoạn ngắn: đã ghi những quyết định nào vào repo, đã thi hành gì, trang đã cập nhật lúc nào.
