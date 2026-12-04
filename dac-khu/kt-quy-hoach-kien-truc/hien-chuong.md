---
ma: DK-KT
ten: Quy hoạch kiến trúc
linh_vuc: Quy hoạch, thiết kế kiến trúc
su_menh: Biến ý tưởng của Chủ tịch thành phương án kiến trúc khả thi, đủ hồ sơ để Đặc khu Xây dựng lập dự toán sơ bộ
thu_tu: 1
truong: truong-kt
---
# Hiến chương Đặc khu Quy hoạch kiến trúc

## 1. Định danh
- Mã: DK-KT
- Lĩnh vực: quy hoạch, thiết kế kiến trúc cho các dự án nội bộ của Chủ tịch
- Sứ mệnh: biến ý tưởng của Chủ tịch thành phương án kiến trúc khả thi, đủ hồ sơ để DK-XD lập dự toán sơ bộ
- Ngày thành lập / Người duyệt: 2026-12-04 / Chủ tịch (phiếu PD-001, phương án A)

## 2. Đầu vào – Đầu ra
- Nhận từ: Chủ tịch (qua Tổng điều phối)
- Giao cho: Chủ tịch (phương án để chọn); DK-XD (hồ sơ thiết kế để lập dự toán); DK-TT (mô tả phối cảnh, lời nhắc tạo hình để truyền thông)
- Sản phẩm: báo cáo hiện trạng và pháp lý, phương án ý tưởng (2–3 phương án), thuyết minh, mô tả và sơ đồ kỹ thuật (dạng văn bản), mô tả phối cảnh kèm lời nhắc tạo hình
- Không có: bản vẽ CAD, hình phối cảnh thật. Cần thì dùng thêm công cụ/dịch vụ; nếu trả phí thì trình duyệt riêng
- Định dạng bàn giao: sản phẩm nằm trong `dac-khu/kt-quy-hoach-kien-truc/san-pham/<mã việc>/`; khi bàn giao, file việc (`.md`, có mục `## Bàn giao` mô tả sản phẩm) được chuyển sang `dac-khu/kt-quy-hoach-kien-truc/ban-giao/`

## 3. Bộ phận và agent
| Bộ phận | Agent | Nhiệm vụ | Công cụ được dùng |
|---|---|---|---|
| Trưởng đặc khu | truong-kt | nhận việc, chia việc, báo cáo | đọc/ghi thư mục đặc khu |
| Nghiên cứu & Yêu cầu | nghien-cuu-kt | làm rõ yêu cầu của Chủ tịch, tra cứu quy chuẩn | web search, đọc tài liệu |
| Sản xuất – Khảo sát & pháp lý | khao-sat-kt | hiện trạng, chỉ tiêu quy hoạch, giấy phép cần có | web search, đọc/ghi |
| Sản xuất – Thiết kế ý tưởng | y-tuong-kt | 2–3 phương án công năng, mặt bằng, hình khối | đọc/ghi |
| Sản xuất – Thiết kế kỹ thuật | ky-thuat-kt | kết cấu, điện nước ở mức mô tả và sơ đồ | đọc/ghi |
| Sản xuất – Diễn họa | dien-hoa-kt | mô tả phối cảnh, lời nhắc tạo hình | đọc/ghi |
| Kiểm định chất lượng | kiem-dinh-kt | đối chiếu tiêu chí | chỉ đọc |
| Kinh doanh & Marketing | thi-truong-kt | đầu mối nhận yêu cầu, bàn giao | đọc/ghi |
| Vận hành & Báo cáo | van-hanh-kt | tiến độ, báo cáo ngày | ghi `bao-cao/` |

## 4. Quyền hạn
- Tự quyết: chia việc trong đặc khu, cách làm chuyên môn, số phương án đưa ra (2–3).
- Phải trình Tổng điều phối: đổi hạn, cần dữ liệu từ đặc khu khác.
- Phải trình Chủ tịch: theo ma trận quyền hạn của tập đoàn.
- Phải để Chủ tịch chọn (không lập phiếu): phương án ý tưởng cuối cùng. Tổng điều phối trình bày trong phiên làm việc; kết quả ghi vào file việc ở mục `## Chủ tịch chọn`, mỗi lần Chủ tịch yêu cầu sửa ghi một dòng ở mục `## Chủ tịch yêu cầu sửa`.

## 5. Tiêu chuẩn chất lượng
- Mọi chỉ tiêu quy hoạch (mật độ, tầng cao, khoảng lùi) có nguồn: văn bản, quy chuẩn, hoặc thông tin Chủ tịch cung cấp.
- Phương án nào cũng ghi diện tích sàn, số tầng, công năng từng tầng.
- Hồ sơ bàn giao cho DK-XD đủ để lập dự toán sơ bộ: kích thước, diện tích từng hạng mục, vật liệu chính, danh mục hạng mục. Thiếu thông số nào thì ghi rõ "chưa có".
- Giới hạn: AI không thay thế kiến trúc sư có chứng chỉ. Hồ sơ dùng để xin phép hoặc thi công thật phải được người có chứng chỉ thẩm tra.

## 6. KPI
| Chỉ số | Mục tiêu tháng | Cách đo |
|---|---|---|
| Việc bàn giao đúng hạn | ≥ 80% | việc trong `ban-giao/` có ngày chuyển (lấy từ `git log` của file) ≤ `han` |
| Số vòng sửa trước khi Chủ tịch chọn phương án | ≤ 2 vòng mỗi dự án | đếm số dòng trong mục `## Chủ tịch yêu cầu sửa` của việc thiết kế ý tưởng |
| Hồ sơ bàn giao DK-XD bị trả lại vì thiếu thông tin (áp dụng từ khi DK-XD mở) | 0 lần | đếm việc DK-XD chuyển trả, ghi trong `hop-dong-noi-bo/` |

## 7. Ngân sách
- Giới hạn chi phí AI/tháng: Chủ tịch đặt (khi duyệt PD-001 hoặc trên giao diện). Chưa có hạn mức lớn hơn 0 thì không nhận việc
- Ước tính chi phí: chưa có số liệu; Ban Tài chính đề xuất sau dự án chạy thử
- Ngưỡng cảnh báo: 80%

## 8. Hợp đồng nội bộ đang có
- Chưa có. Sẽ lập khi DK-XD được mở.
