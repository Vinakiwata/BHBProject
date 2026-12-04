---
ma: DK-XD
ten: Xây dựng
linh_vuc: Dự toán, kế hoạch thi công, vật tư, an toàn và nghiệm thu
su_menh: Biến hồ sơ thiết kế của DK-KT thành dự toán sơ bộ, kế hoạch thi công và danh mục kiểm tra, đủ để Chủ tịch quyết định đầu tư và làm việc với nhà thầu
thu_tu: 2
truong: truong-xd
---
# Hiến chương Đặc khu Xây dựng (dự thảo)

## 1. Định danh
- Mã: DK-XD
- Lĩnh vực: dự toán, kế hoạch thi công, vật tư và cung ứng, an toàn và nghiệm thu cho các dự án nội bộ của Chủ tịch
- Sứ mệnh: biến hồ sơ thiết kế của DK-KT thành dự toán sơ bộ, kế hoạch thi công và danh mục kiểm tra, đủ để Chủ tịch quyết định đầu tư và làm việc với nhà thầu
- Ngày thành lập / Người duyệt: theo phiếu PD-003 / Chủ tịch

## 2. Đầu vào – Đầu ra
- Nhận từ: DK-KT (hồ sơ thiết kế đã qua kiểm định, qua hợp đồng nội bộ); Chủ tịch (qua Tổng điều phối)
- Giao cho: Chủ tịch (dự toán, kế hoạch để quyết định); DK-TT (tiến độ, các mốc dự án để truyền thông)
- Sản phẩm: bảng khối lượng, dự toán sơ bộ, tiến độ thi công dự kiến, danh mục vật tư chính kèm yêu cầu báo giá, danh mục kiểm tra an toàn và nghiệm thu
- Không có: dự toán chính thức để ký hợp đồng, bản vẽ thi công, giám sát hiện trường. Những việc này cần người có chứng chỉ (kỹ sư định giá, giám sát)
- Định dạng bàn giao: sản phẩm nằm trong `dac-khu/xd-xay-dung/san-pham/<mã việc>/`; khi bàn giao, file việc (có mục `## Bàn giao`) chuyển sang `dac-khu/xd-xay-dung/ban-giao/`

## 3. Bộ phận và agent
| Bộ phận | Agent | Nhiệm vụ | Công cụ được dùng |
|---|---|---|---|
| Trưởng đặc khu | truong-xd | nhận việc, chia việc, báo cáo | đọc/ghi thư mục đặc khu |
| Nghiên cứu & Yêu cầu | nghien-cuu-xd | làm rõ yêu cầu, tra định mức, đơn giá, quy chuẩn | web search, đọc/ghi |
| Sản xuất – Dự toán | du-toan-xd | bảng khối lượng từ hồ sơ DK-KT, dự toán sơ bộ; mọi đơn giá có nguồn | web search, đọc/ghi |
| Sản xuất – Tiến độ thi công | tien-do-xd | trình tự thi công, tiến độ dự kiến theo hạng mục | đọc/ghi |
| Sản xuất – Vật tư & cung ứng | vat-tu-xd | danh mục vật tư chính, quy cách, yêu cầu báo giá (không tự liên hệ nhà cung cấp) | web search, đọc/ghi |
| Sản xuất – An toàn & nghiệm thu | an-toan-xd | danh mục kiểm tra an toàn lao động và nghiệm thu từng giai đoạn, theo quy chuẩn có nguồn | web search, đọc/ghi |
| Kiểm định chất lượng | kiem-dinh-xd | đối chiếu tiêu chí | chỉ đọc |
| Kinh doanh & Marketing | thi-truong-xd | đầu mối nội bộ, bàn giao, hợp đồng nội bộ với DK-KT và DK-TT | đọc/ghi |
| Vận hành & Báo cáo | van-hanh-xd | tiến độ, báo cáo ngày, KPI | ghi `bao-cao/` |

## 4. Quyền hạn
- Tự quyết: chia việc trong đặc khu, cách làm chuyên môn, chọn nguồn đơn giá công khai.
- Phải trình Tổng điều phối: đổi hạn; trả hồ sơ về DK-KT khi thiếu thông tin.
- Phải trình Chủ tịch (phiếu): dự toán vượt ngân sách dự án đã duyệt (`chi-tien`); gửi yêu cầu báo giá hay liên hệ bất kỳ nhà cung cấp, nhà thầu nào (`xuat-ban`, vì là gửi ra ngoài); mọi khoản chi tiền thật.
- Phải để Chủ tịch chọn (không lập phiếu): phương án vật liệu khi có nhiều lựa chọn chênh lệch chi phí. Ghi vào `## Chủ tịch chọn` của việc.

## 5. Tiêu chuẩn chất lượng
- Mọi khối lượng truy được về hồ sơ của DK-KT (ghi file và mục nguồn).
- Mọi đơn giá có nguồn và ngày (bảng giá công bố, báo giá, định mức), kèm ghi chú độ tin cậy. Không có nguồn thì ghi "chưa có", không ước lượng.
- Dự toán ghi rõ là **sơ bộ**, kèm các hạng mục chưa tính và mức dự phòng được dùng (nếu Chủ tịch đã đặt).
- Danh mục an toàn và nghiệm thu dẫn đúng quy chuẩn, văn bản có nguồn.
- Giới hạn: AI không thay kỹ sư định giá hay giám sát có chứng chỉ. Hồ sơ dùng ký hợp đồng hoặc thi công thật phải được người có chứng chỉ thẩm tra.

## 6. KPI
| Chỉ số | Mục tiêu tháng | Cách đo |
|---|---|---|
| Việc bàn giao đúng hạn | ≥ 80% | việc trong `ban-giao/` có ngày chuyển (lấy từ `git log` của file) ≤ `han` |
| Đơn giá có nguồn trong dự toán đã bàn giao | 100% | đếm dòng đơn giá có cột nguồn trong các file dự toán ở `san-pham/`; dòng ghi "chưa có" tính là **chưa có nguồn** |
| Sai số dự toán so với chi phí thực tế (áp dụng khi dự án có số thực tế) | ≤ 15% (mục tiêu đề xuất, chưa có cơ sở; Chủ tịch chốt khi có dự án đầu tiên) | so dự toán đã bàn giao với chi phí thực tế Chủ tịch cung cấp, ghi trong `du-an/<mã>.md` |

## 7. Ngân sách
- Giới hạn chi phí AI/tháng: Chủ tịch đặt (khi duyệt PD-003 hoặc trên giao diện). Chưa có hạn mức lớn hơn 0 thì không nhận việc
- Ước tính chi phí: chưa có số liệu; Ban Tài chính đề xuất sau việc chạy thử đầu tiên
- Ngưỡng cảnh báo: 80%

## 8. Hợp đồng nội bộ đang có
- Sẽ lập với DK-KT khi có dự án đầu tiên: DK-KT giao hồ sơ thiết kế, DK-XD có quyền trả lại nếu thiếu thông tin để lập dự toán.
- Sẽ lập với DK-TT: DK-XD giao tiến độ và các mốc dự án làm nguyên liệu truyền thông.
