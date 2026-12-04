# Thiết kế Tập đoàn Đặc khu AI – Vòng 2

Cập nhật: 2026-12-04 · Bản gốc có thể chỉnh sửa: [Claude Doc](https://claude.ai/artifact/Lsf9eZLFSh3yUoajWtKdis)

## Tổng quan

Tập đoàn là một hệ thống AI agent chạy trên Claude Code. Chủ tịch đứng đầu, bên dưới là các đặc khu, mỗi đặc khu sản xuất một nhóm lĩnh vực. Giai đoạn đầu, các đặc khu chỉ phục vụ dự án nội bộ của Chủ tịch, chưa nhận khách hàng bên ngoài.

| Quyết định | Đã chốt |
| --- | --- |
| Người vận hành | AI agent; Chủ tịch là con người duy nhất |
| Nền tảng | Claude Code: mỗi đặc khu là một thư mục, mỗi bộ phận là một subagent |
| Phục vụ | Dự án nội bộ của Chủ tịch |
| Cơ chế bộ phận | Lai: tập đoàn giữ Chiến lược, Tài chính, Kiểm soát, Hạ tầng AI; đặc khu tự lo sản xuất và marketing |
| Số đặc khu giai đoạn 1 | 3: Quy hoạch kiến trúc, Xây dựng, Truyền thông |
| Giai đoạn 2 | Giải trí và các đặc khu khác, sinh ra từ công cụ tạo đặc khu |
| Thông báo | Telegram; tạm hoãn vì tài khoản đang bị giới hạn, chờ kết quả khiếu nại |

## Cơ cấu tổ chức

Tập đoàn có 3 tầng. Chủ tịch chỉ nhận trình duyệt và giao lệnh qua Tổng điều phối. Văn phòng tập đoàn giữ 4 ban dùng chung. Các đặc khu tự lo sản xuất và marketing của mình.

```mermaid
flowchart TD
    CT["Chủ tịch (con người)<br/>Duyệt tiền, sản phẩm ra ngoài, đặc khu, kế hoạch"]
    subgraph VP["Văn phòng tập đoàn"]
        TDP["Tổng điều phối<br/>Phiên Claude Code chính: chia việc, tổng hợp"]
        CL["Ban Chiến lược<br/>Kế hoạch tháng/quý · KPI"]
        TC["Ban Tài chính<br/>Ngân sách, chi phí AI · cảnh báo 80%"]
        KS["Ban Kiểm soát<br/>Duyệt trước khi trình · chỉ đọc"]
        HT["Ban Hạ tầng AI<br/>Agent, skill, công cụ · kho tri thức"]
    end
    KT["Quy hoạch kiến trúc (DK-KT)<br/>Khảo sát, pháp lý · Thiết kế ý tưởng<br/>Thiết kế kỹ thuật · Diễn họa 3D"]
    XD["Xây dựng (DK-XD)<br/>Dự toán · Tiến độ thi công<br/>Vật tư, cung ứng · An toàn, nghiệm thu"]
    TT["Truyền thông (DK-TT)<br/>Chiến lược nội dung · Sản xuất nội dung<br/>Quản lý kênh · Phân tích số liệu"]
    MOI["Đặc khu mới – giai đoạn 2<br/>Giải trí (DK-GT)…<br/>tạo bằng skill tao-dac-khu"]
    CT --> TDP
    VP --> KT
    VP --> XD
    VP --> TT
    VP -.-> MOI
```

Đặc khu nào cũng có thêm 5 bộ phận khung: Trưởng đặc khu · Nghiên cứu & Yêu cầu · Kiểm định chất lượng · Kinh doanh & Marketing · Vận hành & Báo cáo.

## Ma trận quyền hạn

Chủ tịch duyệt bốn nhóm việc: tiền, sản phẩm đưa ra ngoài, mở hoặc đóng đặc khu, kế hoạch tháng/quý. Mọi việc khác do agent tự quyết trong phạm vi đã duyệt và ghi nhật ký để Chủ tịch xem lại.

| Loại việc | Chủ tịch | Tổng điều phối | Trưởng đặc khu | Bộ phận |
| --- | --- | --- | --- | --- |
| Chi tiền, hoặc vượt ngân sách đã duyệt | Duyệt | Đề xuất | Đề xuất | Không |
| Đưa sản phẩm ra ngoài (đăng bài, gửi đi, xuất bản) | Duyệt | Trình, sau khi Ban Kiểm soát đạt | Trình | Không |
| Mở/đóng đặc khu, thêm/bỏ bộ phận | Duyệt | Đề xuất (kèm Hiến chương) | Đề xuất | Không |
| Kế hoạch và KPI tháng/quý | Duyệt | Tổng hợp từ các đặc khu | Lập cho đặc khu mình | Góp ý |
| Chia việc giữa các đặc khu | Xem báo cáo | Tự quyết | Thực hiện | — |
| Chia việc trong đặc khu | — | Xem báo cáo | Tự quyết | Thực hiện |
| Cách làm chuyên môn (bản vẽ, nội dung, dự toán) | — | — | Duyệt nội bộ | Tự quyết |
| Sửa lỗi, làm lại theo kết quả kiểm định | — | — | Tự quyết | Thực hiện |

Quy tắc khi không chắc: việc nào không có trong bảng thì xếp vào mức cao hơn một bậc. Agent dừng lại và hỏi, không tự làm.

## Mẫu Hiến chương đặc khu

Mỗi đặc khu được định nghĩa bằng một file `hien-chuong.md`. Công cụ tạo đặc khu sau này chỉ cần đọc file này để dựng toàn bộ thư mục, agent và quy tắc. Mọi đặc khu đều có 5 bộ phận khung; chỉ phần tổ sản xuất là khác nhau.

Mẫu đầy đủ: [`templates/hien-chuong-mau.md`](../templates/hien-chuong-mau.md).

## Ba đặc khu giai đoạn 1

Ba đặc khu nối thành một chuỗi: Kiến trúc thiết kế, Xây dựng lập kế hoạch thi công từ bản thiết kế đó, Truyền thông quảng bá dự án. Vì chỉ phục vụ nội bộ, bộ phận Kinh doanh & Marketing của mỗi đặc khu tạm làm vai "đầu mối khách hàng nội bộ": nhận đặt hàng, làm rõ yêu cầu, bàn giao.

| Đặc khu | Mã | Tổ sản xuất | Sản phẩm đầu ra | KPI gợi ý |
| --- | --- | --- | --- | --- |
| Quy hoạch kiến trúc | DK-KT | Khảo sát & pháp lý quy hoạch · Thiết kế ý tưởng · Thiết kế kỹ thuật · Diễn họa | Báo cáo hiện trạng, phương án kiến trúc, thuyết minh, hồ sơ bàn giao cho DK-XD | Số phương án được duyệt lần đầu; số vòng sửa |
| Xây dựng | DK-XD | Dự toán · Tiến độ thi công · Vật tư & cung ứng · An toàn & nghiệm thu | Dự toán, bảng khối lượng, tiến độ, danh mục vật tư, checklist nghiệm thu | Sai số dự toán so với thực tế; tỷ lệ việc đúng hạn |
| Truyền thông | DK-TT | Chiến lược nội dung · Sản xuất nội dung (bài, hình, video) · Quản lý kênh · Phân tích số liệu | Kế hoạch nội dung, bài viết, kịch bản video, báo cáo hiệu quả kênh | Số nội dung được duyệt; lượt xem/tương tác |

Hợp đồng nội bộ mẫu giữa các đặc khu:

- **DK-KT → DK-XD:** hồ sơ thiết kế đã qua Kiểm soát; DK-XD có quyền trả lại nếu thiếu thông tin để lập dự toán.
- **DK-KT, DK-XD → DK-TT:** hình diễn họa, tiến độ, các mốc dự án làm nguyên liệu truyền thông.
- **DK-TT → Chủ tịch:** mọi nội dung đăng ra ngoài đều phải trình duyệt.

Đặc khu Giải trí (DK-GT) để sang giai đoạn 2. Đặc khu này sẽ là đặc khu đầu tiên được tạo bằng công cụ tạo đặc khu, để thử nghiệm công cụ.

## Quy trình vận hành

Một lệnh đi từ Chủ tịch xuống tổ sản xuất, qua hai lớp kiểm tra, rồi mới được bàn giao. Việc thuộc bốn nhóm cần duyệt thì phải có phiếu trình Chủ tịch trước khi bàn giao.

```mermaid
flowchart LR
    A["Chủ tịch ra lệnh"] --> B["Tổng điều phối<br/>chia việc đặc khu"]
    B --> C["Trưởng đặc khu<br/>chia việc cho các tổ"]
    C --> D["Tổ sản xuất<br/>làm sản phẩm"]
    D --> E["Kiểm định<br/>đối chiếu tiêu chí"]
    E -- "không đạt" --> D
    E --> F["Ban Kiểm soát<br/>rà soát cấp tập đoàn"]
    F -- "không đạt" --> C
    F --> G{"Cần duyệt?"}
    G -- "có" --> H["Phiếu chờ duyệt<br/>van-phong/cho-duyet/"]
    H -- "Chủ tịch duyệt" --> I["Bàn giao, báo cáo<br/>ban-giao/"]
    G -- "không" --> I
```

Báo cáo: bộ phận Vận hành của mỗi đặc khu ghi nhật ký vào `bao-cao/`. Tổng điều phối gộp thành báo cáo ngày cho Chủ tịch: việc xong, việc chờ duyệt, lỗi, chi phí AI đã dùng.

## Triển khai trên Claude Code

Tập đoàn là một thư mục (repo) duy nhất. Chủ tịch mở Claude Code ở thư mục gốc, nên phiên làm việc chính là Tổng điều phối. Các bộ phận là subagent, các quy trình lặp lại là skill.

```text
tap-doan/
├── CLAUDE.md                     # Luật tập đoàn: vai Tổng điều phối, ma trận quyền hạn
├── .claude/
│   ├── agents/                   # Subagent của 4 ban + trưởng các đặc khu
│   │   ├── ban-chien-luoc.md
│   │   ├── ban-tai-chinh.md
│   │   ├── ban-kiem-soat.md
│   │   ├── ban-ha-tang.md
│   │   ├── truong-kt.md / truong-xd.md / truong-tt.md
│   │   └── ...                   # các tổ sản xuất, đặt tiền tố theo mã đặc khu
│   └── skills/
│       ├── giao-viec/            # quy trình nhận lệnh → chia việc
│       ├── trinh-duyet/          # lập phiếu trình Chủ tịch
│       ├── bao-cao-ngay/
│       └── tao-dac-khu/          # đọc Hiến chương → dựng đặc khu mới
├── van-phong/
│   ├── ke-hoach/                 # kế hoạch tháng/quý đã duyệt
│   ├── cho-duyet/                # phiếu trình Chủ tịch (mỗi việc 1 file)
│   ├── ngan-sach.md
│   └── tri-thuc/                 # kho tri thức dùng chung
├── dac-khu/
│   ├── kt-quy-hoach-kien-truc/
│   │   ├── CLAUDE.md             # luật riêng của đặc khu
│   │   ├── hien-chuong.md
│   │   ├── nhan-viec/  dang-lam/  ban-giao/
│   │   └── bao-cao/
│   ├── xd-xay-dung/
│   └── tt-truyen-thong/
└── hop-dong-noi-bo/              # HĐ giao nhận giữa các đặc khu
```

Nguyên tắc triển khai:

- **Việc đi qua thư mục.** Việc được giao là một file trong `nhan-viec/`. Khi xong thì chuyển sang `ban-giao/`. Nhìn vào thư mục là biết tiến độ, không cần thêm công cụ.
- **Phiếu trình duyệt là file.** Mỗi việc cần Chủ tịch duyệt là một file trong `van-phong/cho-duyet/`, có dòng `Trạng thái: Chờ duyệt`. Sau này bot Telegram chỉ cần theo dõi thư mục này.
- **Kiểm soát chỉ đọc.** Agent Kiểm định và Ban Kiểm soát chỉ được cấp quyền đọc, nên không tự sửa sản phẩm mình đang chấm.
- **Luật hai tầng.** `CLAUDE.md` ở gốc giữ luật chung. `CLAUDE.md` trong từng đặc khu giữ luật chuyên môn và được nạp khi agent làm việc trong thư mục đó.

## Lộ trình triển khai

Làm theo 4 bước. Mỗi bước chỉ bắt đầu khi bước trước đạt điều kiện chuyển.

1. ✅ **Dựng khung tập đoàn** (xong 2026-12-04). Tạo thư mục, `CLAUDE.md` gốc, agent Tổng điều phối, 4 ban, và các skill giao-viec, trinh-duyet.
    - Điều kiện chuyển: giao một việc thử, việc đi đúng luồng và có phiếu trình duyệt trong `cho-duyet/`.
2. **Chạy thử một đặc khu: Quy hoạch kiến trúc.** Viết Hiến chương DK-KT, tạo các agent, chạy một dự án nội bộ nhỏ từ đầu đến cuối.
    - Điều kiện chuyển: sản phẩm qua được Kiểm định và Ban Kiểm soát, Chủ tịch duyệt.
3. **Mở rộng chuỗi: Xây dựng và Truyền thông.** Thêm DK-XD, DK-TT và các hợp đồng nội bộ, chạy một dự án đi qua cả 3 đặc khu.
    - Điều kiện chuyển: hồ sơ được giao nhận giữa các đặc khu mà không cần Chủ tịch can thiệp.
4. **Công cụ tạo đặc khu và kênh Telegram.** Đóng gói skill tao-dac-khu, thử bằng việc tạo DK-GT. Nối bot Telegram vào `cho-duyet/` khi tài khoản hết bị giới hạn.

Việc tiếp theo:

- [ ] Chủ tịch chọn tên tập đoàn và tên riêng cho các đặc khu (nếu muốn)
- [ ] Chủ tịch chọn dự án nội bộ đầu tiên để chạy thử DK-KT
- [ ] Chủ tịch đặt ngân sách chi phí AI mỗi tháng cho từng đặc khu
- [x] Claude viết `CLAUDE.md` gốc và file agent Tổng điều phối (bước 1)
- [ ] Chủ tịch duyệt phiếu PD-001 mở Đặc khu Quy hoạch kiến trúc
- [ ] Theo dõi @SpamBot để biết khi nào tài khoản Telegram hết bị giới hạn
