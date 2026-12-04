# Mô hình đặc khu chuẩn

Đặc khu nào của tập đoàn cũng được dựng theo **một khuôn duy nhất**: một hiến chương, một bộ luật riêng, 5 bộ phận khung giống hệt nhau, và 2 đến 4 tổ sản xuất là phần riêng của từng lĩnh vực. Mọi đặc khu dùng chung một vòng đời công việc gồm 7 bước. Khuôn nằm ở `templates/dac-khu-chuan/`. Đặc khu đầu tiên dựng theo khuôn này là **DK-KT – Quy hoạch kiến trúc** (theo phiếu PD-001, Chủ tịch duyệt ngày 2026-12-04).

## 1. Sơ đồ tổng thể

```mermaid
flowchart TB
    CT["Chủ tịch<br/>Duyệt 4 nhóm việc · chọn phương án"]
    subgraph VP["Văn phòng tập đoàn"]
        TDP["Tổng điều phối<br/>(phiên Claude chính)<br/>giao việc · điều phối vòng đời"]
        BKS["Ban Kiểm soát<br/>rà trước khi trình (chỉ đọc)"]
        BTC["Ban Tài chính<br/>hạn mức · chi phí AI"]
        BCL["Ban Chiến lược<br/>kế hoạch · KPI"]
        BHT["Ban Hạ tầng AI<br/>dựng đặc khu từ khuôn"]
    end
    subgraph DK["Đặc khu (ví dụ DK-KT)"]
        direction TB
        HC["Hiến chương<br/>hien-chuong.md"]
        LR["Luật riêng<br/>CLAUDE.md"]
        subgraph KHUNG["5 bộ phận khung (giống nhau ở mọi đặc khu)"]
            TR["Trưởng đặc khu<br/>lập kế hoạch việc"]
            NC["Nghiên cứu & Yêu cầu<br/>làm rõ đề bài"]
            KD["Kiểm định<br/>chấm theo tiêu chí (chỉ đọc)"]
            TT["Thị trường<br/>đầu mối · bàn giao"]
            VH["Vận hành & Báo cáo<br/>tiến độ · báo cáo ngày"]
        end
        subgraph SX["Tổ sản xuất (riêng từng lĩnh vực, 2–4 tổ)"]
            T1["Tổ 1"]
            T2["Tổ 2"]
            T3["Tổ …"]
        end
        subgraph TM["Thư mục công việc"]
            NV["nhan-viec/"] --> DL["dang-lam/"] --> BG["ban-giao/"]
            SP["san-pham/MA-VIEC/"]
            BC["bao-cao/"]
        end
    end
    DKK["Đặc khu khác<br/>(qua hợp đồng nội bộ)"]

    CT -- lệnh --> TDP
    TDP -- phiếu trình --> CT
    TDP -- việc mới --> NV
    TDP -. gọi lần lượt .-> KHUNG
    TDP -. gọi .-> SX
    SX -- sản phẩm --> SP
    BG -- hồ sơ --> DKK
    TDP --> BKS
    BTC -. hạn mức .-> DK
    BHT -. dựng từ khuôn .-> DK
```

**Sơ đồ dạng chữ** (đọc được ở mọi nơi):

```text
CHỦ TỊCH ─ duyệt 4 nhóm việc · chọn phương án
   │  lệnh ↓        ↑ phiếu trình, báo cáo
TỔNG ĐIỀU PHỐI (phiên Claude chính) ─ giao việc, gọi lần lượt từng agent
   ├─ Ban Kiểm soát ...... rà mọi phiếu trước khi trình (chỉ đọc)
   ├─ Ban Tài chính ...... hạn mức, chi phí AI
   ├─ Ban Chiến lược ..... kế hoạch, KPI
   └─ Ban Hạ tầng AI ..... dựng đặc khu từ khuôn
        │
        ▼
ĐẶC KHU (ví dụ DK-KT, thư mục dac-khu/<tên>/)
   ├─ Hiến chương (hien-chuong.md) ..... sứ mệnh, quyền hạn, tiêu chuẩn, KPI
   ├─ Luật riêng (CLAUDE.md) ........... cách làm việc trong đặc khu
   ├─ 5 BỘ PHẬN KHUNG (giống nhau ở mọi đặc khu)
   │    ├─ Trưởng đặc khu ........ lập kế hoạch việc
   │    ├─ Nghiên cứu & Yêu cầu .. làm rõ đề bài, tra cứu
   │    ├─ Kiểm định ............. chấm theo tiêu chí (chỉ đọc)
   │    ├─ Thị trường ............ đầu mối, bàn giao
   │    └─ Vận hành & Báo cáo .... tiến độ, báo cáo ngày, KPI
   ├─ TỔ SẢN XUẤT (2–4 tổ, riêng từng lĩnh vực)
   │    DK-KT: Khảo sát & pháp lý · Thiết kế ý tưởng · Thiết kế kỹ thuật · Diễn họa
   └─ THƯ MỤC CÔNG VIỆC
        nhan-viec/ → dang-lam/ → ban-giao/   (trạng thái việc = thư mục chứa nó)
        san-pham/<mã việc>/                  (file sản phẩm)
        bao-cao/                             (báo cáo ngày)
        │
        └─ hồ sơ bàn giao ──► ĐẶC KHU KHÁC (qua hop-dong-noi-bo/)
```

**Đọc sơ đồ:** Chủ tịch chỉ làm việc với Tổng điều phối. Tổng điều phối đưa việc vào `nhan-viec/` của đặc khu, rồi **lần lượt gọi** từng agent của đặc khu, từ Trưởng đến các tổ, Kiểm định, Thị trường và Vận hành. Việc phải gọi lần lượt là do giới hạn của Claude Code: subagent không gọi được subagent khác. Vì vậy Trưởng đặc khu chỉ **lập kế hoạch**, không tự sai các tổ. Người điều khiển vòng đời là Tổng điều phối, theo skill `chay-dac-khu`.

## 2. Chi tiết từng thành phần

### 2.1. Thành phần tĩnh

| Thành phần | File | Nội dung | Ai viết | Ai đổi |
|---|---|---|---|---|
| Hiến chương | `dac-khu/<thư mục>/hien-chuong.md` | Mã, sứ mệnh, đầu vào/đầu ra, bộ phận, quyền hạn, tiêu chuẩn chất lượng, KPI, ngân sách | Ban Hạ tầng (từ bản Chủ tịch duyệt) | Chỉ khi có phiếu `dac-khu` được duyệt |
| Luật riêng | `dac-khu/<thư mục>/CLAUDE.md` | Quy tắc chuyên môn, cách đặt tên sản phẩm, cách ghi nhật ký; Claude Code tự nạp khi làm việc trong thư mục | Ban Hạ tầng | Ban Hạ tầng, báo Tổng điều phối |
| Agent | `.claude/agents/<vai>-<mã>.md` | Vai trò, đầu vào, đầu ra, công cụ được dùng, những việc không được làm | Ban Hạ tầng (từ khuôn) | Ban Hạ tầng |
| Dòng ngân sách | `van-phong/ngan-sach.json` | Hạn mức chi phí AI tháng và số đã dùng | Ban Hạ tầng tạo, hạn mức = 0 | Chủ tịch đặt hạn mức; Ban Tài chính cập nhật số đã dùng |

### 2.2. Năm bộ phận khung

| Bộ phận | Agent | Nhận | Làm | Ghi ra | Công cụ | Không được làm |
|---|---|---|---|---|---|---|
| Trưởng đặc khu | `truong-<mã>` | Việc trong `nhan-viec/` | Chọn tổ, chia bước, đặt tiêu chí, chuyển việc sang `dang-lam/` | Mục `## Kế hoạch của Trưởng đặc khu` trong file việc | Đọc, ghi, `git mv` | Làm thay việc chuyên môn của tổ |
| Nghiên cứu & Yêu cầu | `nghien-cuu-<mã>` | Việc đã có kế hoạch | Làm rõ đề bài, tra cứu quy chuẩn, liệt kê thông tin còn thiếu | Mục `## Yêu cầu đã làm rõ`, `## Cần Chủ tịch trả lời`, nguồn tham khảo | Đọc, ghi, tìm kiếm web | Tự đoán số liệu Chủ tịch chưa cho |
| Kiểm định | `kiem-dinh-<mã>` | Sản phẩm trong `san-pham/<mã việc>/` | Chấm theo tiêu chí của việc và tiêu chuẩn trong hiến chương | Trả lời KẾT LUẬN ĐẠT / KHÔNG ĐẠT; Tổng điều phối ghi vào mục `## Kiểm định` | **Chỉ đọc** | Sửa sản phẩm mình đang chấm |
| Thị trường | `thi-truong-<mã>` | Việc đã qua kiểm định | Viết tóm tắt bàn giao cho người nhận, chuyển việc sang `ban-giao/`, cập nhật hợp đồng nội bộ | Mục `## Bàn giao` | Đọc, ghi, `git mv` | Đưa sản phẩm ra ngoài tập đoàn khi chưa có phiếu được duyệt |
| Vận hành & Báo cáo | `van-hanh-<mã>` | Toàn bộ thư mục đặc khu | Đếm việc, phát hiện trễ hạn, tính KPI | `bao-cao/<ngày>.md` | Đọc, ghi, `git log` | Đổi trạng thái việc |

### 2.3. Tổ sản xuất

| Thuộc tính | Quy định |
|---|---|
| Số lượng | 2 đến 4 tổ, ghi trong hiến chương |
| Agent | `<tên tổ>-<mã>`, mỗi tổ một agent |
| Nhận | Bước được giao trong `## Kế hoạch của Trưởng đặc khu` |
| Ghi ra | Sản phẩm trong `san-pham/<mã việc>/`; mỗi lần làm thêm một dòng vào `## Nhật ký` của việc |
| Công cụ | Đọc, ghi; tìm kiếm web chỉ cấp cho tổ cần tra cứu |
| Không được làm | Bịa số liệu; sửa sản phẩm của tổ khác; tự đổi trạng thái việc |

DK-KT có 4 tổ: Khảo sát & pháp lý (`khao-sat-kt`), Thiết kế ý tưởng (`y-tuong-kt`), Thiết kế kỹ thuật (`ky-thuat-kt`), Diễn họa (`dien-hoa-kt`).

### 2.4. Thư mục công việc

| Thư mục | Chứa | Ai chuyển file vào |
|---|---|---|
| `nhan-viec/` | Việc mới, chưa có kế hoạch | Tổng điều phối (skill `giao-viec`) |
| `dang-lam/` | Việc đã có kế hoạch, đang làm | Trưởng đặc khu |
| `ban-giao/` | Việc đã qua kiểm định và đã bàn giao | Thị trường |
| `san-pham/<mã việc>/` | File sản phẩm của từng việc | Các tổ sản xuất |
| `bao-cao/` | Báo cáo ngày | Vận hành |

### 2.5. Kết nối ra ngoài đặc khu

| Với | Qua | Khi nào |
|---|---|---|
| Chủ tịch | Tổng điều phối: phiếu trình (4 nhóm việc), hoặc hỏi trong phiên làm việc (chọn phương án, trả lời câu hỏi) | Khi việc vượt quyền, hoặc có mục `## Cần Chủ tịch trả lời` |
| Ban Kiểm soát | Tổng điều phối gọi | Trước mọi phiếu trình |
| Ban Tài chính | `van-phong/ngan-sach.json`, `van-phong/chi-phi/` | Trước khi nhận việc (hạn mức phải lớn hơn 0); cuối phiên |
| Đặc khu khác | `hop-dong-noi-bo/` | Khi sản phẩm của đặc khu này là đầu vào của đặc khu kia |

## 3. Vòng đời một việc (skill `chay-dac-khu`)

```mermaid
flowchart LR
    A["0. Kiểm tra<br/>hạn mức > 0"] --> B["1. Trưởng<br/>lập kế hoạch<br/>→ dang-lam/"]
    B --> C["2. Nghiên cứu<br/>làm rõ đề bài"]
    C -->|thiếu thông tin| Q(["Hỏi Chủ tịch"])
    Q --> C
    C --> D["3. Tổ sản xuất<br/>làm từng bước<br/>→ san-pham/"]
    D --> E{"4. Kiểm định<br/>đạt?"}
    E -->|"không: sửa 1 lần, chấm lại<br/>lần 2 vẫn không đạt: báo Chủ tịch"| D
    E -->|đạt| F{"5. Thuộc 4 nhóm<br/>phải duyệt?"}
    F -->|có| G(["Phiếu trình<br/>→ chờ Chủ tịch"])
    G --> H
    F -->|không| H["6. Thị trường<br/>bàn giao<br/>→ ban-giao/"]
    H --> I["7. Vận hành<br/>ghi báo cáo<br/>· commit"]
```

**Dạng chữ:**

```text
0 Kiểm tra hạn mức > 0
1 Trưởng lập kế hoạch ............ nhan-viec/ → dang-lam/
2 Nghiên cứu làm rõ đề bài ....... thiếu thông tin → hỏi Chủ tịch
3 Tổ sản xuất làm từng bước ...... → san-pham/<mã việc>/
4 Kiểm định ...................... không đạt → sửa 1 lần, chấm lại; lần 2 vẫn không đạt → báo Chủ tịch
5 Thuộc 4 nhóm phải duyệt? ....... có → phiếu trình, chờ Chủ tịch
6 Thị trường bàn giao ............ dang-lam/ → ban-giao/ · commit
7 Vận hành ghi báo cáo ........... bao-cao/<ngày>.md · commit
```

| Bước | Agent | Đầu ra kiểm tra được |
|---|---|---|
| 0 | Tổng điều phối | Hạn mức của đặc khu trong `ngan-sach.json` lớn hơn 0. Bằng 0 thì dừng, báo Chủ tịch |
| 1 | Trưởng | File việc ở `dang-lam/`, có `## Kế hoạch của Trưởng đặc khu`, `nguoi_lam` đã điền |
| 2 | Nghiên cứu | Có `## Yêu cầu đã làm rõ`. Có `## Cần Chủ tịch trả lời` thì dừng, hỏi Chủ tịch |
| 3 | Tổ sản xuất | Có file trong `san-pham/<mã việc>/` và dòng mới trong `## Nhật ký` |
| 4 | Kiểm định | `## Kiểm định` ghi ĐẠT. Sau 2 lần KHÔNG ĐẠT thì dừng, báo Chủ tịch |
| 5 | Tổng điều phối | Nếu thuộc 4 nhóm: có phiếu `PD-xxx` (skill `trinh-duyet`) |
| 6 | Thị trường | File việc ở `ban-giao/`, có `## Bàn giao` |
| 7 | Vận hành | `bao-cao/<ngày>.md` cập nhật; commit |

## 4. Dựng đặc khu mới từ khuôn

1. Ban Chiến lược hoặc Tổng điều phối soạn hiến chương theo `templates/hien-chuong-mau.md`, trình phiếu `loai: dac-khu`.
2. Chủ tịch duyệt.
3. Ban Hạ tầng làm theo `templates/dac-khu-chuan/README.md`: thay các chỗ giữ `{{...}}`, tạo thư mục, agent, dòng ngân sách.
4. Ban Kiểm soát rà đặc khu mới theo mô hình này.
5. Chủ tịch đặt hạn mức. Từ lúc đó đặc khu nhận việc.

Bước 3 sau này sẽ được tự động hóa thành skill `tao-dac-khu` (lộ trình bước 4).
