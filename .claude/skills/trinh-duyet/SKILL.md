---
name: trinh-duyet
description: Lập phiếu trình Chủ tịch duyệt (van-phong/cho-duyet/PD-xxx.md) cho việc thuộc 4 nhóm phải duyệt - chi tiền/vượt ngân sách, đưa sản phẩm ra ngoài, mở/đóng đặc khu, kế hoạch tháng/quý. Phiếu phải qua Ban Kiểm soát trước khi trình.
---

# Trình duyệt

## 1. Xác định loại phiếu
| Việc | `loai` |
|---|---|
| Chi tiền thật, vượt ngân sách | `chi-tien` |
| Đăng, gửi, xuất bản ra ngoài | `xuat-ban` |
| Mở/đóng đặc khu, thêm/bỏ bộ phận | `dac-khu` |
| Kế hoạch, KPI tháng/quý | `ke-hoach` |

Không thuộc nhóm nào thì **không lập phiếu**. Tổng điều phối hoặc đặc khu tự quyết.

## 2. Viết phiếu
Mã mới = số `PD-` lớn nhất trong `van-phong/cho-duyet/` + 1 (3 chữ số). Tạo `van-phong/cho-duyet/PD-xxx.md`:

```markdown
---
ma: PD-004
tieu_de: <Chủ tịch đọc tiêu đề là biết cần quyết gì>
loai: chi-tien
dac_khu: DK-XD            # hoặc VAN-PHONG
du_an: DA-001             # để trống nếu không thuộc dự án
nguoi_de_xuat: <tổ hoặc ban>
ngay_tao: YYYY-MM-DD HH:MM
so_tien: 2400000000       # chỉ với chi-tien; số nguyên, không dấu chấm
don_vi: VND
kiem_soat: chua
trang_thai: cho-duyet
---
## Đề xuất
<một câu: xin Chủ tịch duyệt gì>

## Lý do
- <có số liệu thì ghi nguồn>

## Phương án thay thế
- <nếu có; với mỗi phương án nêu được/mất>

## Nếu không duyệt
<chuyện gì xảy ra, việc nào bị chặn>

## Sản phẩm đính kèm
- `<đường dẫn file trong repo>`
```

Phiếu `ke-hoach`: phần Đề xuất dẫn tới `van-phong/ke-hoach/<YYYY-MM>.md` và chép bảng mục tiêu/KPI vào phiếu.
Phiếu `dac-khu`: đính kèm bản hiến chương theo `templates/hien-chuong-mau.md`.

## 3. Qua Ban Kiểm soát
Gọi subagent `ban-kiem-soat` với đường dẫn phiếu.
- **ĐẠT:** đặt `kiem_soat: dat`, thêm mục `## Ban Kiểm soát` ghi "Đạt" và ngày.
- **KHÔNG ĐẠT:** sửa theo đề nghị rồi gọi lại. Sau 2 lần vẫn không đạt thì vẫn trình nhưng để `kiem_soat: chua` và ghi rõ các vấn đề còn lại trong mục `## Ban Kiểm soát`.

Với `chi-tien`, gọi thêm `ban-tai-chinh` để xác nhận số tiền và mức vượt ngân sách, rồi ghi kết quả vào phần Lý do.

## 4. Sau khi trình
- Không làm việc đang chờ duyệt. Các việc khác không phụ thuộc vẫn làm bình thường.
- Commit: `Trình duyệt PD-xxx: <tiêu đề>`.
- Báo Chủ tịch: "Đã trình PD-xxx, mời Chủ tịch xem trên giao diện (`python3 ui/chu_tich.py`)."
- Quyết định của Chủ tịch được xử lý ở skill `bat-dau-phien`.
