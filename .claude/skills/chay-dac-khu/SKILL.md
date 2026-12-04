---
name: chay-dac-khu
description: Chạy vòng đời 7 bước của một việc trong một đặc khu - Tổng điều phối lần lượt gọi Trưởng đặc khu, Nghiên cứu, các tổ sản xuất, Kiểm định, Thị trường, Vận hành. Dùng khi một đặc khu có việc trong nhan-viec/ hoặc dang-lam/ cần làm tiếp, hoặc Chủ tịch gõ /chay-dac-khu <mã việc>.
---

# Chạy đặc khu

Mô hình: `docs/05-mo-hinh-dac-khu-chuan.md`, mục 3. Subagent không gọi được subagent khác, nên **Tổng điều phối là người gọi từng agent**. Mỗi agent chỉ làm phần của mình rồi trả lời lại.

Việc `<MA_VIEC>-xxx` thuộc đặc khu có mã viết thường `<ma>` (ví dụ `KT-003`, `kt`). Thư mục đặc khu: thư mục trong `dac-khu/` có `hien-chuong.md` ghi đúng mã.

## Bước 0 – Điều kiện
- Đặc khu có hạn mức lớn hơn 0 trong `van-phong/ngan-sach.json`. Không có thì dừng, báo Chủ tịch đặt hạn mức.
- Các việc ở `## Phụ thuộc` đã ở `ban-giao/`. Chưa xong thì chạy việc phụ thuộc trước, hoặc báo Chủ tịch.

## Bước 1 – Kế hoạch
Việc đang ở `nhan-viec/` thì gọi `truong-<ma>`. Kết quả "KHÔNG NHẬN" hoặc "CẦN TỔ MỚI" thì dừng và báo Chủ tịch. Nếu cần tổ mới, đó là việc thêm bộ phận, phải lập phiếu `dac-khu`.

## Bước 2 – Làm rõ
Gọi `nghien-cuu-<ma>`. Nếu kết quả là "CẦN CHỦ TỊCH TRẢ LỜI": hỏi Chủ tịch ngay trong phiên, ghi câu trả lời vào cuối mục `## Cần Chủ tịch trả lời` (dạng `→ Chủ tịch: ...`), rồi gọi lại `nghien-cuu-<ma>`. Chủ tịch không có mặt thì dừng ở đây và nêu câu hỏi trong báo cáo.

## Bước 3 – Sản xuất
Với mỗi bước trong `## Kế hoạch của Trưởng đặc khu`, theo thứ tự: đặt `nguoi_lam` = agent của bước đó, rồi gọi agent tổ kèm mã việc và số bước. Sau mỗi bước, cập nhật `tien_do` (bước xong / tổng số bước × 90, làm tròn).

Bước là **chọn phương án** (ví dụ phương án ý tưởng): trình bày ngắn các phương án cho Chủ tịch, ghi lựa chọn vào `## Chủ tịch chọn`. Chủ tịch yêu cầu sửa thì ghi một dòng vào `## Chủ tịch yêu cầu sửa` rồi gọi lại tổ.

## Bước 4 – Kiểm định
Gọi `kiem-dinh-<ma>`. Chép kết luận vào `## Kiểm định` của file việc, dạng `- YYYY-MM-DD HH:MM · Lần n · ĐẠT/KHÔNG ĐẠT · <vấn đề chính>`.
- KHÔNG ĐẠT: gọi lại các tổ theo "Đề nghị sửa", rồi kiểm định lần 2.
- Lần 2 vẫn KHÔNG ĐẠT: dừng, báo Chủ tịch kèm các vấn đề còn lại.

## Bước 5 – Có phải trình không
Sản phẩm sẽ chi tiền, đưa ra ngoài tập đoàn, đổi cơ cấu đặc khu, hoặc là kế hoạch/KPI → chạy skill `trinh-duyet` rồi dừng việc này cho đến khi Chủ tịch quyết.

## Bước 6 – Bàn giao
Gọi `thi-truong-<ma>`. Đặt `tien_do: 100`, `nguoi_lam` = `thi-truong-<ma>`. **Commit ngay**: `<mã việc>: <tiêu đề> – bàn giao`. Phải commit trước bước 7, vì Vận hành đếm việc xong trong ngày bằng `git log`.

## Bước 7 – Báo cáo và lưu
Gọi `van-hanh-<ma>`, rồi commit báo cáo: `<mã việc>: báo cáo <ngày>`. Việc dừng giữa chừng (chờ Chủ tịch, kiểm định không đạt) thì commit với tên bước đang dừng. Nếu phiên có công cụ artifact thì chạy skill `dong-bo-claude` bước 3 để trang Văn phòng Chủ tịch thấy tiến độ.

## Báo Chủ tịch
Một đoạn ngắn gồm: việc đã đến bước nào, sản phẩm ở đâu, có câu hỏi hay phiếu nào đang chờ Chủ tịch không.
