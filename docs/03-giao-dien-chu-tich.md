# Giao diện Chủ tịch

Có hai bản, cùng màn hình, cùng định dạng dữ liệu:

| Bản | Mở ở đâu | Quyết định được ghi vào repo khi nào |
|---|---|---|
| Trên Claude: [Văn phòng Chủ tịch](https://claude.ai/artifact/QJvEJCV8G6Xo19FRVADWiC) | Ứng dụng Claude (web, điện thoại, máy tính) | Khi Chủ tịch nhắn Claude "đồng bộ" (skill `dong-bo-claude`, công cụ `tools/dong-bo/dong_bo.py`) |
| Chạy từ repo: `python3 ui/chu_tich.py` | Trình duyệt trên máy có repo | Ngay lập tức (ghi file trên máy); lên GitHub ở lần commit kế tiếp |

Bản trên Claude lưu quyết định vào kho dữ liệu của trang (collection `yeu_cau`), hiện "Đã quyết, chờ ghi" và cho phép rút lại trước khi đồng bộ. Chỉ chủ trang (Chủ tịch) được ghi. Mã nguồn: `ui/claude/van-phong-chu-tich.html`.

## Bản chạy từ repo

Giao diện web chạy trên máy tính của Chủ tịch. Nó đọc và ghi thẳng vào các thư mục của tập đoàn trong repo này, nên không cần cơ sở dữ liệu. Agent ghi file, Chủ tịch xem và duyệt trên giao diện, quyết định được ghi lại vào chính các file đó.

## Chạy

Cần Python 3.8 trở lên, không phải cài thêm thư viện. macOS/Linux dùng lệnh `python3`; Windows dùng `python` hoặc `py`.

macOS chưa có Python: chạy `xcode-select --install`, hoặc tải bộ cài ở python.org.

```bash
# Xem thử với dữ liệu mẫu (mỗi lần chạy là một bản sao mới, thao tác không ảnh hưởng repo)
python3 ui/chu_tich.py --mau

# Chạy với dữ liệu thật của tập đoàn (thư mục gốc repo)
python3 ui/chu_tich.py
```

Trình duyệt tự mở `http://127.0.0.1:8765`. Tham số khác: `--cong 9000` để đổi cổng, `--goc <thư mục>` để chỉ định thư mục dữ liệu, `--khong-mo` để không tự mở trình duyệt.

Giao diện chỉ nghe ở `127.0.0.1`, nên máy khác trong mạng không truy cập được.

## Các màn hình

| Màn hình | Xem gì | Làm gì |
|---|---|---|
| Tổng quan | Số phiếu chờ duyệt, việc đang làm, cảnh báo, chi phí AI; thẻ từng đặc khu | Bấm vào để đi tới phiếu, đặc khu |
| Chờ duyệt | Danh sách phiếu trình theo trạng thái, nội dung chi tiết từng phiếu | Duyệt / Từ chối / Hỏi thêm, kèm ghi chú |
| Dự án | Tiến độ từng dự án qua các đặc khu (KT → XD → TT) | Xem việc và phiếu thuộc dự án |
| Đặc khu | Hiến chương, bảng việc 3 cột (Chờ nhận, Đang làm, Đã bàn giao), báo cáo gần nhất | Mở chi tiết từng việc |
| Ngân sách & Giao việc | Hạn mức và chi phí AI tháng của từng đơn vị; các lệnh đã giao | Sửa hạn mức; giao việc mới cho Tổng điều phối |

Giao diện tự tải lại dữ liệu mỗi 15 giây.

Giao diện không tải script nào từ bên ngoài, vì trang có quyền duyệt phiếu. Sơ đồ mermaid trong tài liệu hiện dưới dạng mã, có nút mở bản hình trên GitHub. Tài liệu có sơ đồ nên kèm một bản sơ đồ dạng chữ.

## Định dạng dữ liệu

Mọi file `.md` bắt đầu bằng phần thông tin (front matter) dạng `khoa: giá trị` nằm giữa hai dòng `---`, sau đó là nội dung markdown tự do. Agent phải ghi đúng các khóa dưới đây để giao diện hiển thị được.

```text
van-phong/
├── cho-duyet/<MA>.md        Phiếu trình Chủ tịch
├── lenh/<MA>.md             Lệnh Chủ tịch giao (giao diện tạo)
├── canh-bao/<MA>.md         Cảnh báo do agent nêu
├── ngan-sach.json           Hạn mức và chi phí AI tháng
└── nhat-ky-duyet.md         Nhật ký các quyết định (giao diện ghi)
du-an/<MA>.md                Dự án
dac-khu/<thu-muc>/
├── hien-chuong.md           Hiến chương (thông tin đặc khu)
├── nhan-viec/<MA>.md        Việc chờ nhận
├── dang-lam/<MA>.md         Việc đang làm
├── ban-giao/<MA>.md         Việc đã bàn giao
└── bao-cao/<YYYY-MM-DD>.md  Báo cáo ngày
```

Trạng thái của một việc chính là thư mục chứa nó. Agent chuyển file sang thư mục khác khi trạng thái đổi.

### Phiếu trình – `van-phong/cho-duyet/PD-001.md`

```markdown
---
ma: PD-001
tieu_de: Dự toán Nhà phố A vượt 8% ngân sách
loai: chi-tien            # chi-tien | xuat-ban | dac-khu | ke-hoach
dac_khu: DK-XD            # hoặc VAN-PHONG
du_an: DA-001
nguoi_de_xuat: Tổ Dự toán
ngay_tao: 2026-12-04 09:10
so_tien: 2400000000       # không bắt buộc
don_vi: VND
kiem_soat: dat            # dat | chua — Ban Kiểm soát đã rà chưa
trang_thai: cho-duyet     # cho-duyet | hoi-them | da-duyet | tu-choi
---
Nội dung đề xuất, lý do, phương án thay thế...
```

Khi Chủ tịch quyết định, giao diện đổi `trang_thai`, thêm `ngay_quyet_dinh`, và ghi một dòng vào mục `## Quyết định của Chủ tịch` cuối file. Phiếu `hoi-them` là phiếu Chủ tịch cần thêm thông tin. Agent bổ sung nội dung rồi đặt lại `trang_thai: cho-duyet`.

### Dự án – `du-an/DA-001.md`

```markdown
---
ma: DA-001
ten: Nhà phố A
trang_thai: dang-chay     # dang-chay | tam-dung | xong
giai_doan: DK-XD          # đặc khu đang giữ dự án
cac_dac_khu: DK-KT, DK-XD, DK-TT
bat_dau: 2026-11-20
han: 2027-01-31
---
Mô tả dự án.
```

### Hiến chương – `dac-khu/<thu-muc>/hien-chuong.md`

Theo mẫu `templates/hien-chuong-mau.md`, cần thêm phần thông tin:

```markdown
---
ma: DK-KT
ten: Quy hoạch kiến trúc
linh_vuc: Quy hoạch, thiết kế kiến trúc
su_menh: Biến ý tưởng của Chủ tịch thành phương án kiến trúc khả thi
thu_tu: 1                 # thứ tự hiển thị (theo chuỗi KT → XD → TT)
truong: truong-kt
---
```

### Việc – `dac-khu/<thu-muc>/dang-lam/KT-003.md`

```markdown
---
ma: KT-003
tieu_de: Thiết kế kỹ thuật kết cấu Nhà phố A
du_an: DA-001
to: Thiết kế kỹ thuật
nguoi_lam: thiet-ke-ky-thuat-kt
han: 2026-12-03
uu_tien: cao              # cao | thuong | thap
tien_do: 70               # %, không bắt buộc
---
Mô tả việc, tiêu chí hoàn thành, nhật ký làm việc...
```

### Ngân sách – `van-phong/ngan-sach.json`

```json
{
  "thang": "2026-12",
  "don_vi": "USD",
  "nguong_canh_bao": 80,
  "cac_don_vi": {
    "DK-KT": {"ten": "Quy hoạch kiến trúc", "han_muc": 60, "da_dung": 21.4},
    "VAN-PHONG": {"ten": "Văn phòng tập đoàn", "han_muc": 30, "da_dung": 9.8}
  }
}
```

Ban Tài chính cập nhật `da_dung`. Chủ tịch sửa `han_muc` trên giao diện.

### Lệnh giao việc – `van-phong/lenh/L-20261204-101500.md`

Giao diện tạo file này khi Chủ tịch giao việc, với `trang_thai: moi`. Tổng điều phối đọc lệnh mới, chia việc, rồi đổi `trang_thai` thành `da-nhan` và sau đó `xong`.

### Cảnh báo – `van-phong/canh-bao/CB-001.md`

```markdown
---
ma: CB-001
muc_do: cao               # cao | trung-binh
dac_khu: DK-XD
ngay_tao: 2026-12-04 08:30
trang_thai: mo            # mo | da-xu-ly
---
Nội dung cảnh báo.
```

Ngoài các file cảnh báo, giao diện tự cảnh báo khi một việc chưa bàn giao mà đã quá hạn, hoặc khi chi phí AI của một đơn vị vượt ngưỡng cảnh báo.
