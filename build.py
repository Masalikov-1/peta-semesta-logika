"""Rakit Peta Semesta Logika.

    python3 build.py            # D3 dari cdnjs (untuk terbit)
    python3 build.py --lokal    # D3 dari node_modules (uji tanpa jaringan)

1. Hitung data: peta argumen + tata letak, spektrum logika (lewat logika.py),
   matriks dwimatra, heksagram.
2. Kompilasi TypeScript (src/ → dist/) dengan tsc.
3. Rakit halaman di akar repo: index.html (data disisipkan) dan js/.
   GitHub Pages menyajikan akar branch main apa adanya.
"""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import konten as K
import logika as L

AKAR = Path(__file__).parent
D3 = AKAR / "node_modules" / "d3" / "dist" / "d3.min.js"
D3_CDN = "https://cdnjs.cloudflare.com/ajax/libs/d3/7.9.0/d3.min.js"

LAJUR_X = {"L": 0, "C": 250, "R": 500}
BARIS_Y = 150


def data_peta() -> dict:
    simpul = [
        {"id": i, "judul": j, "jenis": jn, "lajur": lj, "baris": b, "hlm": h, "ringkas": r,
         "tx": LAJUR_X[lj], "ty": b * BARIS_Y}
        for (i, j, jn, lj, b, h, r) in K.SIMPUL
    ]
    ids = {s["id"] for s in simpul}
    jenis = {s["id"]: s["jenis"] for s in simpul}
    relasi = []
    for dari, ke, label in K.RELASI:
        assert dari in ids and ke in ids, (dari, ke)
        relasi.append({"dari": dari, "ke": ke, "label": label, "kritik": jenis[dari] == "kritik"})
    assert set(K.TUR) <= ids and len(K.TUR) == len(set(K.TUR))
    assert ids <= set(K.TUR), f"simpul di luar tur: {ids - set(K.TUR)}"
    posisi = {(s["lajur"], s["baris"]) for s in simpul}
    assert len(posisi) == len(simpul), "dua simpul menempati sel yang sama"
    return {
        "simpul": simpul,
        "relasi": relasi,
        "tur": K.TUR,
        "lajur": [{"nama": "Metafisika", "x": LAJUR_X["L"]}, {"nama": "Epistemologi", "x": LAJUR_X["R"]}],
    }


def data_spektrum() -> dict:
    P, Q = L.at("P"), L.at("Q")
    tautologi = [
        ("lem", "Tiada jalan tengah", L.atau(P, L.neg(P)), ""),
        ("lnk", "Nonkontradiksi", L.neg(L.dan(P, L.neg(P))), ""),
        ("id", "Identitas (material)", L.maka(P, P), ""),
    ]
    inferensi = [
        ("simp", "Penyederhanaan", [L.dan(P, Q)], P,
         "Sah di keempatnya: salah satu yang tersisa di seluruh spektrum."),
        ("ledak", "Ledakan", [L.dan(P, L.neg(P))], Q,
         "Sah di K3, gagal di LP: dua logika ini saling bercermin."),
        ("sd", "Silogisme disjungtif", [P, L.atau(L.neg(P), Q)], Q, ""),
    ]
    logika = list(L.LOGIKA)
    baris = []
    for i, nama, f, cat in tautologi:
        hasil = {l: dict(zip(("ok", "contoh"), L.sah([], f, l))) for l in logika}
        baris.append({"id": i, "jenis": "tautologi", "nama": nama, "tulis": "⊨ " + L.tulis(f),
                      "catatan": cat, "hasil": hasil})
    for i, nama, prem, kes, cat in inferensi:
        hasil = {l: dict(zip(("ok", "contoh"), L.sah(prem, kes, l))) for l in logika}
        tulis = ", ".join(L.tulis(p) for p in prem) + " ⊨ " + L.tulis(kes)
        baris.append({"id": i, "jenis": "inferensi", "nama": nama, "tulis": tulis,
                      "catatan": cat, "hasil": hasil})
    kontra = L.dan(P, L.neg(P))
    baris.append({"id": "kontra", "jenis": "dapat", "nama": "Kontradiksi yang benar",
                  "tulis": L.tulis(kontra) + " benar",
                  "catatan": "Persegi bulat; ‘bujang yang belum sekaligus sudah menikah’ (hlm. 398).",
                  "hasil": {l: dict(zip(("ok", "contoh"), L.dapat(kontra, l))) for l in logika}})
    baris.append({"id": "celah", "jenis": "dapat", "nama": "Celah nilai",
                  "tulis": "P tidak benar, tidak salah",
                  "catatan": "Proposisi tanpa nilai-kebenaran (hlm. 399).",
                  "hasil": {l: {"ok": "n" in L.LOGIKA[l], "contoh": "P=n" if "n" in L.LOGIKA[l] else None}
                            for l in logika}})
    akses = L.akses()
    info = []
    for l in logika:
        nama, ket = K.LOGIKA_INFO[l]
        nilai = L.LOGIKA[l]
        info.append({"id": l, "nama": nama, "ket": ket,
                     "nilai": [{"k": v, "nama": K.NAMA_NILAI[v], "tanda": L.tertandai(L.NILAI[v])} for v in nilai],
                     "jangkau": akses[l], "valuasi2": len(nilai) ** 2})
    return {"logika": info, "baris": baris, "verifikasi": L.verifikasi(2),
            "nol": K.NOL, "catatan": K.CATATAN_SPEKTRUM}


def data_matriks() -> dict:
    m = dict(K.MATRIKS)
    m["lapis"] = [{"id": i, "nama": n, "ket": k} for i, n, k in K.MATRIKS["lapis"]]
    return m


def rakit(lokal: bool = False) -> None:
    data = {"peta": data_peta(), "spektrum": data_spektrum(), "matriks": data_matriks(), "heksa": K.HEKSA}
    v = data["spektrum"]["verifikasi"]
    print(f"verifikasi: {v['jumlah_formula']} formula, tautologi {v['tautologi']}, LP=Klasik {v['lp_sama_klasik']}")
    print("akses:", {l["id"]: l["jangkau"] for l in data["spektrum"]["logika"]})

    subprocess.run(["tsc", "-p", str(AKAR / "tsconfig.json")], check=True, cwd=AKAR)

    js_dir, vendor = AKAR / "js", AKAR / "vendor"
    if js_dir.exists():
        shutil.rmtree(js_dir)
    js_dir.mkdir()
    for js in (AKAR / "dist").glob("*.js"):
        if js.name != "types.js":  # modul tipe saja, kosong saat dijalankan
            shutil.copy(js, js_dir / js.name)
    if vendor.exists():
        shutil.rmtree(vendor)
    if lokal:  # salinan D3 dari node_modules, untuk uji tanpa jaringan (tidak di-commit)
        vendor.mkdir()
        shutil.copy(D3, vendor / "d3.v7.9.0.min.js")

    muatan = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = (AKAR / "template.html").read_text(encoding="utf-8").replace("<!--DATA-->", muatan)
    html = html.replace("<!--NFORMULA-->", str(v["jumlah_formula"]))
    html = html.replace("<!--D3-->", "vendor/d3.v7.9.0.min.js" if lokal else D3_CDN)
    (AKAR / "index.html").write_text(html, encoding="utf-8")
    print("selesai: index.html,", ", ".join(sorted(f"js/{p.name}" for p in js_dir.glob("*.js"))))


if __name__ == "__main__":
    import sys
    rakit(lokal="--lokal" in sys.argv)
