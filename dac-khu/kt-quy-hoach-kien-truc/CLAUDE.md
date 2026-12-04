# Đặc khu Quy hoạch kiến trúc (DK-KT) – Luật riêng

Thư mục này là Đặc khu Quy hoạch kiến trúc. Luật tập đoàn ở `CLAUDE.md` gốc vẫn áp dụng đầy đủ. File này chỉ thêm luật riêng của đặc khu. Hiến chương: `hien-chuong.md`. Mô hình chung: `docs/05-mo-hinh-dac-khu-chuan.md`.

## Thư mục
| Thư mục | Dùng cho |
|---|---|
| `nhan-viec/` | Việc mới, mã `KT-xxx` |
| `dang-lam/` | Việc đã có kế hoạch |
| `ban-giao/` | Việc đã kiểm định và bàn giao |
| `san-pham/KT-xxx/` | File sản phẩm của từng việc |
| `bao-cao/YYYY-MM-DD.md` | Báo cáo ngày |

## Các mục trong file việc (theo thứ tự, ai ghi)
1. `## Yêu cầu`, `## Tiêu chí hoàn thành`, `## Phụ thuộc` – Tổng điều phối
2. `## Kế hoạch của Trưởng đặc khu` – truong-kt
3. `## Yêu cầu đã làm rõ`, `## Cần Chủ tịch trả lời` – nghien-cuu-kt
4. `## Nhật ký` – các tổ, mỗi lần làm một dòng `- YYYY-MM-DD HH:MM · <agent> · <đã làm gì> · <file>`
5. `## Kiểm định` – Tổng điều phối chép kết luận của kiem-dinh-kt
6. `## Chủ tịch chọn`, `## Chủ tịch yêu cầu sửa` – Tổng điều phối, khi Chủ tịch chọn hoặc yêu cầu sửa
7. `## Bàn giao` – thi-truong-kt

Không xóa hay viết lại mục của người khác. Chỉ thêm vào mục của mình.

## Đặt tên sản phẩm
- `san-pham/KT-xxx/<số thứ tự>-<tên-không-dấu>.md`, ví dụ `01-bao-cao-hien-trang.md`.
- Mỗi file sản phẩm mở đầu bằng: mã việc, tổ làm, ngày, nguồn số liệu.

## Ngân sách
Hạn mức của DK-KT trong `van-phong/ngan-sach.json` bằng 0 thì **không nhận việc**. Báo Tổng điều phối.

## Không được làm
- Bịa số liệu, quy chuẩn, giá. Thiếu thì ghi "chưa có" và nêu cần lấy ở đâu.
- Đưa sản phẩm ra ngoài tập đoàn khi chưa có phiếu được Chủ tịch duyệt.
- Sửa file của đặc khu khác. Giao nhận với đặc khu khác qua `hop-dong-noi-bo/`.
