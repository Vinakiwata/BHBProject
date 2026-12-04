#!/usr/bin/env python3
"""
Giao diện Chủ tịch – Tập đoàn Đặc khu AI

Chạy:
  python3 ui/chu_tich.py --mau      # xem thử với dữ liệu mẫu (bản sao tạm, không đụng repo)
  python3 ui/chu_tich.py            # dữ liệu thật ở thư mục gốc repo

Tham số: --cong 8765  --goc <thư mục dữ liệu>  --khong-mo
Chỉ dùng thư viện có sẵn của Python 3.8+. Chỉ nghe ở 127.0.0.1.
Định dạng dữ liệu: docs/03-giao-dien-chu-tich.md
"""

import argparse
import datetime as dt
import json
import re
import shutil
import sys
import tempfile
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

UI_DIR = Path(__file__).resolve().parent
REPO = UI_DIR.parent
MA_HOP_LE = re.compile(r"^[A-Za-z0-9._-]{1,80}$")
TRANG_THAI_VIEC = ["nhan-viec", "dang-lam", "ban-giao"]
QUYET_DINH = {
    "duyet": ("da-duyet", "ĐÃ DUYỆT"),
    "tu-choi": ("tu-choi", "TỪ CHỐI"),
    "hoi-them": ("hoi-them", "HỎI THÊM"),
}
KHOA = threading.Lock()
GOC = REPO  # được đặt lại trong main()


# ------------------------------------------------------------------ file markdown
def doc_md(path: Path):
    """Trả về (meta, noi_dung) từ file có front matter `khoa: giá trị`."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    meta = {}
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                for ln in lines[1:i]:
                    ln = ln.split(" #", 1)[0]  # bỏ chú thích cuối dòng
                    if ":" in ln:
                        k, v = ln.split(":", 1)
                        meta[k.strip()] = v.strip()
                body = "\n".join(lines[i + 1:]).strip("\n")
                return meta, body
    return meta, text


def ghi_md(path: Path, meta: dict, body: str):
    dong = ["---"]
    for k, v in meta.items():
        dong.append(f"{k}: {str(v).replace(chr(10), ' ').strip()}")
    dong.append("---")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(dong) + "\n\n" + body.strip("\n") + "\n", encoding="utf-8")


def bay_gio():
    return dt.datetime.now().strftime("%Y-%m-%d %H:%M")


def thoi_diem(du_lieu):
    """Lúc Chủ tịch bấm (trang trên Claude gửi kèm `luc`), nếu không có thì là bây giờ."""
    luc = str(du_lieu.get("luc") or "")
    for dang in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
        try:
            return dt.datetime.strptime(luc, dang)
        except ValueError:
            pass
    return dt.datetime.now()


def rel(p: Path):
    try:
        return str(p.relative_to(GOC))
    except ValueError:
        return str(p)


def doc_thu_muc(thu_muc: Path, them=None):
    ds = []
    if not thu_muc.is_dir():
        return ds
    for p in sorted(thu_muc.glob("*.md")):
        try:
            meta, body = doc_md(p)
        except Exception as e:  # file hỏng không làm sập cả giao diện
            meta, body = {"loi": str(e)}, ""
        muc = dict(meta)
        muc.setdefault("ma", p.stem)
        muc["file"] = rel(p)
        muc["noi_dung"] = body
        if them:
            muc.update(them)
        ds.append(muc)
    return ds


# ------------------------------------------------------------------ đọc toàn bộ dữ liệu
def quet():
    vp = GOC / "van-phong"
    dac_khu = []
    dk_goc = GOC / "dac-khu"
    if dk_goc.is_dir():
        for d in sorted(x for x in dk_goc.iterdir() if x.is_dir()):
            hc = d / "hien-chuong.md"
            meta, body = doc_md(hc) if hc.exists() else ({}, "")
            ma = meta.get("ma") or d.name
            viec = []
            for tt in TRANG_THAI_VIEC:
                viec += doc_thu_muc(d / tt, {"trang_thai": tt, "dac_khu": ma})
            bao_cao = doc_thu_muc(d / "bao-cao")
            bao_cao.sort(key=lambda x: x["file"], reverse=True)
            dac_khu.append({
                **meta, "ma": ma, "thu_muc": d.name, "hien_chuong": body,
                "viec": viec, "bao_cao": bao_cao[:5],
            })

    def thu_tu(k):
        try:
            return (int(k.get("thu_tu", 99)), k["thu_muc"])
        except ValueError:
            return (99, k["thu_muc"])
    dac_khu.sort(key=thu_tu)

    ngan_sach = {}
    ns = vp / "ngan-sach.json"
    if ns.exists():
        try:
            ngan_sach = json.loads(ns.read_text(encoding="utf-8"))
        except Exception as e:
            ngan_sach = {"loi": f"ngan-sach.json lỗi: {e}"}

    return {
        "goc": str(GOC),
        "luc": bay_gio(),
        "hom_nay": dt.date.today().isoformat(),
        "phieu": doc_thu_muc(vp / "cho-duyet"),
        "du_an": doc_thu_muc(GOC / "du-an"),
        "dac_khu": dac_khu,
        "ngan_sach": ngan_sach,
        "lenh": sorted(doc_thu_muc(vp / "lenh"), key=lambda x: x["ma"], reverse=True),
        "canh_bao": doc_thu_muc(vp / "canh-bao"),
    }


# ------------------------------------------------------------------ hành động của Chủ tịch
class LoiNguoiDung(Exception):
    def __init__(self, ma_http, thong_bao):
        super().__init__(thong_bao)
        self.ma_http = ma_http


def kiem_ma(ma):
    if not isinstance(ma, str) or not MA_HOP_LE.match(ma):
        raise LoiNguoiDung(400, "Mã không hợp lệ")
    return ma


def duyet(du_lieu):
    ma = kiem_ma(du_lieu.get("ma"))
    qd = du_lieu.get("quyet_dinh")
    ghi_chu = (du_lieu.get("ghi_chu") or "").strip()
    if qd not in QUYET_DINH:
        raise LoiNguoiDung(400, "Quyết định không hợp lệ")
    if qd in ("tu-choi", "hoi-them") and not ghi_chu:
        raise LoiNguoiDung(400, "Cần ghi chú khi từ chối hoặc hỏi thêm")
    path = GOC / "van-phong" / "cho-duyet" / f"{ma}.md"
    if not path.exists():
        raise LoiNguoiDung(404, f"Không tìm thấy phiếu {ma}")
    meta, body = doc_md(path)
    hien_tai = meta.get("trang_thai", "cho-duyet")
    if hien_tai not in ("cho-duyet", "hoi-them"):
        raise LoiNguoiDung(409, f"Phiếu {ma} đã được xử lý ({hien_tai})")

    trang_thai, nhan = QUYET_DINH[qd]
    luc = thoi_diem(du_lieu).strftime("%Y-%m-%d %H:%M")
    meta["trang_thai"] = trang_thai
    meta["ngay_quyet_dinh"] = luc
    dong = f"- {luc} · {nhan}" + (f": {ghi_chu}" if ghi_chu else "")
    tieu_de = "## Quyết định của Chủ tịch"
    body = body.rstrip() + ("\n" if tieu_de in body else f"\n\n{tieu_de}\n") + dong
    ghi_md(path, meta, body)

    nk = GOC / "van-phong" / "nhat-ky-duyet.md"
    if not nk.exists():
        nk.write_text("# Nhật ký quyết định của Chủ tịch\n\n", encoding="utf-8")
    with nk.open("a", encoding="utf-8") as f:
        f.write(f"- {luc} · {ma} · {meta.get('tieu_de', '')} · {nhan}"
                + (f" · {ghi_chu}" if ghi_chu else "") + "\n")
    return {"ma": ma, "trang_thai": trang_thai}


def giao_viec(du_lieu):
    noi_dung = (du_lieu.get("noi_dung") or "").strip()
    if not noi_dung:
        raise LoiNguoiDung(400, "Cần nhập nội dung việc")
    bay = thoi_diem(du_lieu)
    ma = "L-" + bay.strftime("%Y%m%d-%H%M%S")
    meta = {
        "ma": ma,
        "dac_khu": (du_lieu.get("dac_khu") or "").strip() or "Tổng điều phối chọn",
        "du_an": (du_lieu.get("du_an") or "").strip(),
        "han": (du_lieu.get("han") or "").strip(),
        "uu_tien": du_lieu.get("uu_tien") if du_lieu.get("uu_tien") in ("cao", "thuong", "thap") else "thuong",
        "ngay_tao": bay.strftime("%Y-%m-%d %H:%M"),
        "trang_thai": "moi",
    }
    path = GOC / "van-phong" / "lenh" / f"{ma}.md"
    if path.exists():
        raise LoiNguoiDung(409, "Vừa giao một lệnh, thử lại sau 1 giây")
    ghi_md(path, meta, noi_dung)
    return {"ma": ma}


def dat_han_muc(du_lieu):
    ma = kiem_ma(du_lieu.get("don_vi"))
    try:
        han_muc = float(du_lieu.get("han_muc"))
    except (TypeError, ValueError):
        raise LoiNguoiDung(400, "Hạn mức phải là số")
    if han_muc < 0:
        raise LoiNguoiDung(400, "Hạn mức không được âm")
    path = GOC / "van-phong" / "ngan-sach.json"
    ns = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    dv = ns.setdefault("cac_don_vi", {}).setdefault(ma, {"ten": ma, "han_muc": 0, "da_dung": 0})
    dv["han_muc"] = int(han_muc) if han_muc.is_integer() else han_muc
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(ns, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"don_vi": ma, "han_muc": dv["han_muc"]}


HANH_DONG = {"/api/duyet": duyet, "/api/giao-viec": giao_viec, "/api/han-muc": dat_han_muc}


# ------------------------------------------------------------------ máy chủ web
class XuLy(BaseHTTPRequestHandler):
    def gui(self, ma_http, noi_dung, kieu="application/json; charset=utf-8"):
        if isinstance(noi_dung, (dict, list)):
            noi_dung = json.dumps(noi_dung, ensure_ascii=False)
        data = noi_dung.encode("utf-8") if isinstance(noi_dung, str) else noi_dung
        self.send_response(ma_http)
        self.send_header("Content-Type", kieu)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        duong = self.path.split("?", 1)[0]
        if duong in ("/", "/index.html"):
            self.gui(200, (UI_DIR / "index.html").read_bytes(), "text/html; charset=utf-8")
        elif duong == "/api/du-lieu":
            with KHOA:
                self.gui(200, quet())
        elif duong == "/api/tep":
            self.gui_tep()
        else:
            self.gui(404, {"loi": "Không có trang này"})

    def gui_tep(self):
        """Đọc một tài liệu văn bản trong thư mục dữ liệu (để xem file đính kèm của phiếu)."""
        from urllib.parse import parse_qs, urlsplit
        ten = (parse_qs(urlsplit(self.path).query).get("duong") or [""])[0]
        p = (GOC / ten).resolve()
        try:
            p.relative_to(GOC.resolve())
        except ValueError:
            return self.gui(403, {"loi": "Chỉ xem được file trong thư mục dữ liệu"})
        if p.suffix.lower() not in (".md", ".txt", ".csv", ".json") or not p.is_file():
            return self.gui(404, {"loi": f"Không mở được {ten}"})
        meta, body = doc_md(p) if p.suffix.lower() == ".md" else ({}, p.read_text(encoding="utf-8"))
        self.gui(200, {"duong": ten, "meta": meta, "noi_dung": body})

    def do_POST(self):
        ham = HANH_DONG.get(self.path)
        if not ham:
            return self.gui(404, {"loi": "Không có thao tác này"})
        # Header riêng: trang web lạ không gửi được nếu không qua preflight (máy chủ không trả CORS)
        if self.headers.get("X-Chu-Tich") != "1":
            return self.gui(403, {"loi": "Yêu cầu không hợp lệ"})
        try:
            do_dai = int(self.headers.get("Content-Length", 0))
            du_lieu = json.loads(self.rfile.read(do_dai) or b"{}")
            if not isinstance(du_lieu, dict):
                raise ValueError
        except ValueError:
            return self.gui(400, {"loi": "Dữ liệu gửi lên không hợp lệ"})
        try:
            with KHOA:
                kq = ham(du_lieu)
            self.gui(200, {"ok": True, **kq})
        except LoiNguoiDung as e:
            self.gui(e.ma_http, {"loi": str(e)})
        except Exception as e:
            self.gui(500, {"loi": f"Lỗi máy chủ: {e}"})

    def log_message(self, fmt, *args):
        if self.command == "POST":
            sys.stderr.write(f"[{bay_gio()}] {self.command} {self.path} → {args[1] if len(args) > 1 else ''}\n")


def main():
    global GOC
    ap = argparse.ArgumentParser(description="Giao diện Chủ tịch")
    ap.add_argument("--mau", action="store_true", help="dùng dữ liệu mẫu (bản sao tạm)")
    ap.add_argument("--goc", help="thư mục dữ liệu tập đoàn (mặc định: gốc repo)")
    ap.add_argument("--cong", type=int, default=8765)
    ap.add_argument("--khong-mo", action="store_true", help="không tự mở trình duyệt")
    a = ap.parse_args()

    if a.mau:
        tam = Path(tempfile.mkdtemp(prefix="tapdoan-mau-"))
        shutil.copytree(UI_DIR / "du-lieu-mau", tam / "du-lieu", dirs_exist_ok=True)
        GOC = tam / "du-lieu"
        print("Đang dùng DỮ LIỆU MẪU (bản sao tạm, thao tác không ghi vào repo).")
    else:
        GOC = Path(a.goc).resolve() if a.goc else REPO
        if not (GOC / "van-phong").exists() and not (GOC / "dac-khu").exists():
            print(f"Chưa thấy thư mục van-phong/ hoặc dac-khu/ trong {GOC}.")
            print("Giao diện vẫn chạy nhưng sẽ trống. Muốn xem thử: python3 ui/chu_tich.py --mau")

    url = f"http://127.0.0.1:{a.cong}"
    try:
        sv = ThreadingHTTPServer(("127.0.0.1", a.cong), XuLy)
    except OSError:
        sys.exit(f"Cổng {a.cong} đang bận. Thử: python3 ui/chu_tich.py --cong {a.cong + 1}")
    print(f"Dữ liệu: {GOC}")
    print(f"Mở trình duyệt: {url}   (Ctrl+C để dừng)")
    if not a.khong_mo:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        sv.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng.")


if __name__ == "__main__":
    main()
