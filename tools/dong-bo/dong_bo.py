#!/usr/bin/env python3
"""
Đồng bộ dữ liệu tập đoàn giữa repo và trang "Văn phòng Chủ tịch" trên Claude (artifact có db).

Claude (phiên có công cụ artifact) dùng script này theo skill .claude/skills/dong-bo-claude:

  python3 tools/dong-bo/dong_bo.py xuat [--phien phien.json] > ops.json
      Tạo danh sách thao tác db (set/delete) để đưa ảnh chụp dữ liệu repo lên trang.
      phien.json = {"<đường dẫn doc>": <version>, ...} lấy từ db_list (để ghi đè cần ifVersion).
      Doc có trong phien.json mà repo không còn -> delete.

  python3 tools/dong-bo/dong_bo.py ap-dung yeu_cau.json
      Áp dụng các yêu cầu Chủ tịch bấm trên trang vào repo (duyệt phiếu, giao việc, hạn mức),
      bằng đúng các hàm của giao diện Python (ui/chu_tich.py). In kết quả từng yêu cầu.
      yeu_cau.json = [{"id": "...", "data": {...}}, ...] (từ db_list collection yeu_cau).

Chỉ dùng thư viện chuẩn của Python.
"""

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "ui"))
import chu_tich  # noqa: E402

if "--goc" in sys.argv:  # chỉ dùng khi thử nghiệm với thư mục dữ liệu khác
    REPO = Path(sys.argv[sys.argv.index("--goc") + 1]).resolve()
chu_tich.GOC = REPO
DUOI_TEP = (".md", ".txt", ".csv", ".json")


def ma_doc(s):
    """Mã an toàn làm tên doc: chữ, số, - _ ."""
    return re.sub(r"[^A-Za-z0-9._-]", "_", s)[:120]


def anh_chup():
    """Trả về {đường dẫn doc: data} cho toàn bộ dữ liệu tập đoàn."""
    d = chu_tich.quet()
    docs = {}
    for p in d["phieu"]:
        docs[f"phieu/{ma_doc(p['ma'])}"] = p
        # tài liệu đính kèm được nhắc trong phiếu dạng `duong/dan.md`
        for duong in set(re.findall(r"`([\w.\-/]+\.(?:md|txt|csv|json))`", p.get("noi_dung", ""))):
            f = (REPO / duong).resolve()
            try:
                f.relative_to(REPO)
            except ValueError:
                continue
            if f.is_file() and f.suffix in DUOI_TEP and "du-lieu-mau" not in f.parts:
                meta, body = chu_tich.doc_md(f) if f.suffix == ".md" else ({}, f.read_text(encoding="utf-8"))
                docs[f"tep/{ma_doc(duong)}"] = {"duong": duong, "meta": meta, "noi_dung": body}
    for x in d["du_an"]:
        docs[f"du_an/{ma_doc(x['ma'])}"] = x
    for k in d["dac_khu"]:
        for v in k.pop("viec"):
            docs[f"viec/{ma_doc(v['ma'])}"] = v
        for b in k.pop("bao_cao"):
            docs[f"bao_cao/{ma_doc(k['ma'] + '__' + b['ma'])}"] = {**b, "dac_khu": k["ma"]}
        docs[f"dac_khu/{ma_doc(k['ma'])}"] = k
    for x in d["lenh"]:
        docs[f"lenh/{ma_doc(x['ma'])}"] = x
    for x in d["canh_bao"]:
        docs[f"canh_bao/{ma_doc(x['ma'])}"] = x
    docs["chung/ngan-sach"] = d["ngan_sach"] or {}
    docs["chung/dong-bo"] = {"luc": d["luc"], "nguon": "GitHub Vinakiwata/BHBProject"}
    return docs


def xuat(phien_file=None):
    phien = json.loads(Path(phien_file).read_text(encoding="utf-8")) if phien_file else {}
    docs = anh_chup()
    ops = []
    for path, data in docs.items():
        op = {"op": "set", "path": path, "data": data}
        if path in phien:
            op["ifVersion"] = phien[path]
        ops.append(op)
    for path, ver in phien.items():
        if path not in docs and not path.startswith("yeu_cau/"):
            ops.append({"op": "delete", "path": path, "ifVersion": ver})
    # chung/dong-bo ghi cuối cùng: trang thấy mốc thời gian mới tức là dữ liệu đã đủ
    ops.sort(key=lambda o: o["path"] == "chung/dong-bo")
    print(json.dumps(ops, ensure_ascii=False))


def ap_dung(file):
    ds = json.loads(Path(file).read_text(encoding="utf-8"))
    ham = {"duyet": chu_tich.duyet, "giao-viec": chu_tich.giao_viec, "han-muc": chu_tich.dat_han_muc}
    kq = []
    for yc in sorted(ds, key=lambda x: x["data"].get("luc", "")):
        data = yc["data"]
        f = ham.get(data.get("loai"))
        if not f:
            kq.append({"id": yc["id"], "ok": False, "loi": "loại yêu cầu không biết"})
            continue
        try:
            kq.append({"id": yc["id"], "ok": True, **f(data)})
        except chu_tich.LoiNguoiDung as e:
            kq.append({"id": yc["id"], "ok": False, "loi": str(e)})
    print(json.dumps(kq, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "xuat":
        pf = sys.argv[sys.argv.index("--phien") + 1] if "--phien" in sys.argv else None
        xuat(pf)
    elif len(sys.argv) == 3 and sys.argv[1] == "ap-dung":
        ap_dung(sys.argv[2])
    else:
        print(__doc__)
