# Quy trình nội dung và video – Đặc khu Truyền thông (DK-TT, dự thảo)

Mỗi video hoặc bài viết đi qua **8 bước sản xuất** và **2 cổng kiểm duyệt** trước khi được bàn giao: cổng Kiểm duyệt nội dung (nội dung, kỹ thuật, bản quyền) và cổng Kiểm duyệt thương hiệu. Sau đó là **4 bước đăng và đo**, làm thành một **việc riêng** (mã việc mới). Nội dung chỉ được **đăng ra ngoài** khi có phiếu `xuat-ban` được Chủ tịch duyệt. Quy trình này là phần riêng của DK-TT, chạy bên trong vòng đời 7 bước chung của mô hình đặc khu chuẩn (`docs/05-mo-hinh-dac-khu-chuan.md`).

## Sơ đồ (dạng chữ)

```text
Lệnh của Chủ tịch (chủ đề, kênh, hạn)
   │
1  BRIEF ................ Nghiên cứu: khán giả, mục tiêu, tham khảo, thông điệp
   │
2  KỊCH BẢN ............. Tổ Chiến lược nội dung: dàn ý → kịch bản đầy đủ → lời dẫn
   │                        (Chủ tịch chọn hướng nếu có 2 hướng trở lên)
   ├──────────────┬──────────────────────┐
3  VIDEO DÀI      │ VIDEO NGẮN           │
   Tổ Video dài   │ Tổ Video ngắn        │
   storyboard,    │ cắt từ video dài     │
   danh sách cảnh │ hoặc làm riêng;      │
   lời nhắc hình, │ khung dọc 9:16,      │
   giọng, nhạc    │ móc câu 3 giây đầu   │
   │              │                      │
4  TƯ LIỆU ............. hình, giọng, nhạc: tạo/thu bằng công cụ được phép
   │                        (dịch vụ trả phí → phiếu chi tiền)
5  DỰNG ................ kế hoạch dựng + file dựng (khi có công cụ dựng)
   │
6  CỔNG 1 – KIỂM DUYỆT NỘI DUNG (chỉ đọc) ....... không đạt → về tổ, sửa 1 lần
   │
7  CỔNG 2 – KIỂM DUYỆT THƯƠNG HIỆU (chỉ đọc) . không đạt → về tổ, sửa 1 lần
   │
8  BÀN GIAO ............ Thị trường: gói nội dung (danh sách file, tóm tắt) cho Chủ tịch
   │
   └─► Muốn ĐĂNG lên kênh → phiếu xuat-ban → Chủ tịch duyệt → mới đăng
```

## Chi tiết từng bước

| Bước | Ai làm | Đầu vào | Đầu ra (trong `san-pham/TT-xxx/`) | Xong khi |
|---|---|---|---|---|
| 1. Brief | `nghien-cuu-tt` | Lệnh, kênh, khán giả | `01-brief.md`: mục tiêu, khán giả, thông điệp chính, thời lượng, tham khảo có link | Chủ tịch không còn câu hỏi mở, hoặc câu hỏi đã được trả lời |
| 2. Kịch bản / bài viết | `chien-luoc-tt` | Brief | Video: `02-kich-ban.md` (dàn ý, kịch bản theo cảnh, lời dẫn, thời lượng từng đoạn). Bài viết: `02-bai-viet.md` kèm `02-hinh.md` (mô tả hình và lời nhắc tạo hình cho bài) | Đủ mọi cảnh / đủ ý trong brief, đúng độ dài |
| 3a. Video dài | `video-dai-tt` | Kịch bản | `03-storyboard.md`: danh sách cảnh (thời điểm, hình, lời, chữ trên màn hình, âm thanh), lời nhắc tạo hình/giọng | Mỗi cảnh có đủ hình, lời, âm |
| 3b. Video ngắn | `video-ngan-tt` | Kịch bản hoặc storyboard video dài | `03-ngan-<n>.md`: 1–3 bản ngắn 15–60 giây, khung 9:16, móc câu 3 giây đầu, chữ trên màn hình | Mỗi bản đứng được một mình, không cần xem video dài |
| 4. Tư liệu | Tổ video tương ứng | Storyboard | `04-tu-lieu.md`: danh sách tư liệu, nguồn, giấy phép; file tư liệu nếu có công cụ | Mọi tư liệu có nguồn và giấy phép rõ |
| 5. Dựng | Tổ video tương ứng | Tư liệu + storyboard | `05-ke-hoach-dung.md`; file video nếu có công cụ dựng | Kế hoạch dựng khớp storyboard |
| 6. Kiểm duyệt nội dung | `kiem-dinh-tt` (chỉ đọc) | Mọi file của việc | Kết luận ĐẠT / KHÔNG ĐẠT theo danh sách Cổng 1 cho video hoặc cho bài viết | ĐẠT |
| 7. Kiểm duyệt thương hiệu | `thuong-hieu-tt` (chỉ đọc; phương án B: `kiem-dinh-tt`) | Mọi file + bộ nhận diện thương hiệu | Kết luận ĐẠT / KHÔNG ĐẠT theo bộ nhận diện | ĐẠT |
| 8. Bàn giao | `thi-truong-tt` | Nội dung đã qua 2 cổng | `08-ban-giao.md`: danh sách file, tóm tắt cho Chủ tịch (không làm tiêu đề, mô tả, thẻ, lịch đăng) | Gói đủ file, Chủ tịch đọc hiểu được |

## Đăng và đo hiệu quả (việc riêng, tổ Kênh & số liệu)
Tổng điều phối giao một việc mới (skill `giao-viec`) khi Chủ tịch muốn đăng gói nội dung đã bàn giao.

| Bước | Ai làm | Đầu ra | Điều kiện |
|---|---|---|---|
| 9. Lịch đăng | `kenh-tt` | `09-lich-dang.md`: kênh, ngày giờ, tiêu đề, mô tả, thẻ, ý tưởng ảnh bìa cho từng bản | Gói nội dung đã bàn giao |
| 10. Xin đăng | Tổng điều phối | Phiếu `xuat-ban` (skill `trinh-duyet`) kèm lịch đăng | **Chưa có phiếu được duyệt thì không đăng** |
| 11. Đăng | Chủ tịch tự đăng, hoặc công cụ được Chủ tịch cho phép | Link bài đăng ghi vào file việc | Phiếu `xuat-ban` đã duyệt |
| 12. Số liệu | `kenh-tt` | `12-so-lieu.md`: lượt xem, tương tác sau 7 ngày, kèm nguồn | Số liệu do Chủ tịch cung cấp hoặc lấy từ công cụ được kết nối; không có thì ghi "chưa có" |

Bài viết (đăng kèm video hoặc đăng riêng) và hình minh họa cho bài do tổ Chiến lược nội dung soạn. Bài viết qua hai cổng theo danh sách dành cho bài viết ở dưới.

**Theo cơ cấu tổ 2** (đúng sơ đồ ban đầu, xem PD-004): bước 3a, 3b, 4, 5 và hình cho bài do `san-xuat-tt` làm; bước 9 do `quan-ly-kenh-tt`; bước 12 do `phan-tich-tt`. Bước 10 và 11 không đổi (Tổng điều phối lập phiếu, Chủ tịch đăng).

## Quy tắc ở hai cổng
- Mỗi cổng ghi vào mục `## Kiểm định` của việc một dòng có nhãn cổng (phương án B: `kiem-dinh-tt` trả 2 kết luận riêng cho Cổng 1 và Cổng 2 trong một lần gọi, Tổng điều phối ghi 2 dòng): `- YYYY-MM-DD HH:MM · Cổng 1 · Lần 1 · ĐẠT/KHÔNG ĐẠT · <vấn đề chính>`.
- Không đạt: tổ liên quan sửa **1 lần** rồi chấm lại. Lần chấm thứ 2 vẫn không đạt thì **dừng, báo Chủ tịch**, kèm các vấn đề còn lại.
- Phải qua cổng 1 rồi mới sang cổng 2.

## Đối chiếu với vòng đời 7 bước của mô hình chuẩn
| Vòng đời chuẩn (`chay-dac-khu`) | Bước của quy trình video |
|---|---|
| 0. Kiểm tra hạn mức | (giữ nguyên) |
| 1. Trưởng lập kế hoạch | Trưởng chia các bước 2–5 cho tổ Chiến lược nội dung và các tổ video (việc đăng và đo là việc riêng, lập kế hoạch riêng) |
| 2. Nghiên cứu làm rõ | Bước 1 – Brief |
| 3. Tổ sản xuất | Bước 2 – Kịch bản; 3a/3b – Video dài, Video ngắn; 4 – Tư liệu; 5 – Dựng |
| 4. Kiểm định | Bước 6 – Cổng 1; Bước 7 – Cổng 2 (**bước 4 mở rộng thành 2 cổng**: cả hai phương án đều cần sửa bước 4 của skill `chay-dac-khu` để ghi nhãn cổng; phương án A còn thêm việc gọi agent của cổng 2. Đặc khu chỉ có 1 cổng như DK-KT, DK-XD ghi `Cổng 1`) |
| 5. Thuộc 4 nhóm phải duyệt? | Dùng dịch vụ trả phí ở bước 4–5 → phiếu `chi-tien` trước khi dùng. Việc **đăng** không làm trong vòng đời này: bàn giao xong, Tổng điều phối lập phiếu `xuat-ban` riêng |
| 6. Thị trường bàn giao | Bước 8 – Bàn giao gói nội dung (nội bộ, chưa đăng). Bước 9–12 là việc tiếp theo, mã việc riêng |
| 7. Vận hành báo cáo | (giữ nguyên) |

## Danh sách kiểm duyệt

**Cổng 1 – Kiểm duyệt nội dung: video**
1. Nội dung đúng brief và kịch bản; không sai sự thật; số liệu có nguồn.
2. Thời lượng và khung hình đúng loại (dài: 16:9; ngắn: 9:16, 15–60 giây).
3. Bản quyền: hình, nhạc, giọng, phông chữ đều có nguồn và giấy phép dùng được.
4. Không vi phạm chính sách nền tảng sẽ đăng (bạo lực, thông tin sai lệch, quảng cáo trá hình…) và không vi phạm pháp luật Việt Nam về nội dung trên mạng.
5. Không lộ thông tin cá nhân, bí mật của tập đoàn.
6. Không hứa vượt khả năng thật, ví dụ ghi "đã có file video" khi mới có storyboard.

**Cổng 1 – Kiểm duyệt nội dung: bài viết**
1. Đúng brief; không sai sự thật; số liệu và trích dẫn có nguồn.
2. Độ dài và định dạng hợp nền tảng sẽ đăng (ghi trong brief).
3. Bản quyền: hình, đoạn trích, phông chữ có nguồn và giấy phép dùng được.
4. Không vi phạm chính sách nền tảng và pháp luật Việt Nam về nội dung trên mạng.
5. Không lộ thông tin cá nhân, bí mật của tập đoàn.

**Cổng 2 – Kiểm duyệt thương hiệu** (áp dụng cho cả video và bài viết)
1. Tên thương hiệu, logo, khẩu hiệu dùng đúng theo bộ nhận diện.
2. Màu sắc, phông chữ, nhạc hiệu đúng bộ nhận diện.
3. Giọng điệu và cách xưng hô đúng hướng dẫn.
4. Thông điệp không trái với giá trị thương hiệu và các nội dung đã đăng.
5. Mở đầu và kết thúc đúng mẫu (lời chào, kêu gọi theo dõi…) nếu bộ nhận diện có quy định.

**Bộ nhận diện thương hiệu chưa có.** Việc đầu tiên (`TT-001`, do Tổng điều phối giao sau khi có hạn mức lớn hơn 0): soạn bản nháp bộ nhận diện trong `san-pham/TT-001/`. Chủ tịch chốt trong phiên làm việc, rồi Tổng điều phối chép sang `van-phong/tri-thuc/thuong-hieu-video.md`. Chưa chốt thì cổng 2 chỉ kiểm được mục 3 và 4.

## Giới hạn hiện tại (nói thẳng)

- Agent trong Claude Code làm ra được **văn bản**: brief, kịch bản, storyboard, lời dẫn, lời nhắc tạo hình và giọng, kế hoạch dựng, tiêu đề, mô tả.
- **File video thật** cần thêm công cụ. Ví dụ: công cụ tạo video trong ứng dụng Claude, quy trình `videoProduction` sẵn có của Chủ tịch, phần mềm dựng, hoặc dịch vụ tạo hình/giọng. Dịch vụ nào trả phí thì phải có phiếu chi tiền.
- Không đăng gì lên kênh khi chưa có phiếu `xuat-ban` được duyệt.
