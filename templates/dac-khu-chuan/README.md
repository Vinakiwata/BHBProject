# Khuôn đặc khu chuẩn

Ban Hạ tầng AI dựng đặc khu mới từ khuôn này, **chỉ sau khi** Chủ tịch đã duyệt phiếu `loai: dac-khu` kèm hiến chương. Mô tả mô hình: `docs/05-mo-hinh-dac-khu-chuan.md`.

## Chỗ giữ cần thay

| Chỗ giữ | Ý nghĩa | Ví dụ (DK-KT) |
|---|---|---|
| `{{MA}}` | Mã đặc khu | `DK-KT` |
| `{{ma}}` | Mã viết thường, không có `dk-` | `kt` |
| `{{MA_VIEC}}` | Tiền tố mã việc | `KT` |
| `{{TEN}}` | Tên đặc khu | `Quy hoạch kiến trúc` |
| `{{THU_MUC}}` | Tên thư mục trong `dac-khu/` | `kt-quy-hoach-kien-truc` |
| `{{LINH_VUC}}` | Lĩnh vực (một câu) | `Quy hoạch, thiết kế kiến trúc` |
| `{{PHIEU}}` | Phiếu duyệt mở đặc khu | `PD-001` |
| `{{TO_TEN}}`, `{{to}}`, `{{TO_NHIEM_VU}}`, `{{TO_SAN_PHAM}}`, `{{TO_CONG_CU}}` | Riêng từng tổ sản xuất (`agents/to-san-xuat.md.mau`) | `Thiết kế ý tưởng`, `y-tuong`, … |

## Các bước

1. Tạo `dac-khu/{{THU_MUC}}/` gồm:
   - `hien-chuong.md`: bản Chủ tịch đã duyệt. Bỏ chữ "dự thảo", ghi ngày thành lập và mã phiếu. Phần thông tin đầu file có `ma, ten, linh_vuc, su_menh, thu_tu, truong`.
   - `CLAUDE.md`: từ `CLAUDE.md.mau`.
   - Các thư mục `nhan-viec/ dang-lam/ ban-giao/ san-pham/ bao-cao/`, mỗi thư mục có một `.gitkeep`.
2. Tạo agent trong `.claude/agents/`:
   - 5 bộ phận khung: `truong-{{ma}}.md`, `nghien-cuu-{{ma}}.md`, `kiem-dinh-{{ma}}.md`, `thi-truong-{{ma}}.md`, `van-hanh-{{ma}}.md`, lấy từ các file `.mau` cùng tên.
   - Mỗi tổ sản xuất: `{{to}}-{{ma}}.md`, lấy từ `to-san-xuat.md.mau`.
   - Không được còn chỗ giữ `{{` nào. Kiểm tra bằng `grep -rn "{{" dac-khu/{{THU_MUC}} .claude/agents/*-{{ma}}.md`.
3. Thêm vào `van-phong/ngan-sach.json`, trong `cac_don_vi`: `"{{MA}}": {"ten": "{{TEN}}", "han_muc": 0, "da_dung": 0}`.
4. Báo lại danh sách file đã tạo.

Mẫu file việc: `viec-mau.md`.
