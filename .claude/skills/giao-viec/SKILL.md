---
name: giao-viec
description: Biến một lệnh của Chủ tịch (trong chat hoặc file van-phong/lenh/) thành các việc cụ thể trong thư mục nhan-viec/ của đặc khu phù hợp. Dùng khi có lệnh mới hoặc Chủ tịch gõ /giao-viec <nội dung>.
---

# Giao việc

## 1. Ghi nhận lệnh
- Lệnh đến từ chat mà chưa có file: tạo `van-phong/lenh/L-<YYYYMMDD-HHMMSS>.md` theo định dạng trong `docs/03-giao-dien-chu-tich.md`, `trang_thai: moi`.
- Đổi `trang_thai: da-nhan`.

## 2. Kiểm tra quyền hạn trước
Đối chiếu với ma trận quyền hạn trong `CLAUDE.md`. Nếu lệnh **tự nó** đòi hỏi việc phải duyệt (chi tiền, đưa ra ngoài, mở đặc khu, kế hoạch), vẫn chia việc chuẩn bị bình thường, nhưng việc cuối cùng phải là "Lập phiếu trình" chứ không phải "Thực hiện".

## 3. Chọn đặc khu và dự án
- Lệnh đã ghi `dac_khu` thì dùng đặc khu đó. Ghi "Tổng điều phối chọn" thì chọn theo lĩnh vực trong `hien-chuong.md` của các đặc khu.
- **Đặc khu cần dùng chưa tồn tại** (chưa có thư mục trong `dac-khu/`): không tạo việc. Ghi vào lệnh phần `## Ghi chú của Tổng điều phối`: cần mở đặc khu nào. Đề xuất Chủ tịch mở đặc khu (qua skill `trinh-duyet`, `loai: dac-khu`), hoặc hỏi Chủ tịch có muốn Tổng điều phối tạm làm thay không.
- Lệnh thuộc dự án mới: tạo `du-an/DA-xxx.md` (`trang_thai: dang-chay`, `giai_doan` = đặc khu làm đầu tiên).

## 4. Tạo việc
Mỗi việc một file `dac-khu/<thu-muc>/nhan-viec/<KT|XD|TT>-xxx.md`, theo mẫu `templates/dac-khu-chuan/viec-mau.md`:

```markdown
---
ma: KT-006
tieu_de: <động từ + kết quả, dưới 70 ký tự>
du_an: DA-001
to: <tên tổ theo hiến chương>
nguoi_lam:
han: YYYY-MM-DD
uu_tien: cao | thuong | thap
tien_do: 0
lenh: L-20261204-101500
---
## Yêu cầu
<cần làm gì, đầu vào ở đâu>

## Tiêu chí hoàn thành
- <kiểm tra được>

## Phụ thuộc
- <việc nào phải xong trước, nếu có>
```

Quy tắc chia việc:
- Mỗi việc do một tổ làm, xong trong khoảng 1 ngày làm việc của agent. Lớn hơn thì tách nhỏ.
- Hạn của việc không vượt hạn của lệnh. Lệnh không có hạn thì đặt hạn hợp lý và ghi rõ là hạn do Tổng điều phối đặt.
- Việc cần đặc khu khác làm trước thì ghi ở `## Phụ thuộc`, và tạo hợp đồng nội bộ trong `hop-dong-noi-bo/` nếu là giao nhận sản phẩm giữa hai đặc khu.

## 5. Báo lại
- Thêm vào cuối file lệnh: `## Đã chia thành` + danh sách mã việc.
- Commit: `Giao việc <mã lệnh>: <n> việc cho <đặc khu>`.
- Báo Chủ tịch một đoạn ngắn: chia thành mấy việc, cho ai, hạn chót.
