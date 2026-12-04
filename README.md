# Peta Semesta Logika

Visual interaktif untuk mengikuti argumen Bab 8–9 sebuah buku filsafat logika:
*Struktur Metafisis dan Epistemologis Semesta Logika Terpadu* dan
*Spektra Logika Tertata dan Mathesis Universalis*.

Empat tampilan:

1. **Peta argumen**: simpul dan relasi argumen, dengan tur langkah demi langkah,
   zoom, geser, dan simpul yang bisa ditata ulang. Catatan kritis (merah) bisa disembunyikan.
2. **Spektrum logika**: Klasik, K3, LP, FDE, dan spesifikasi nol. Relasi akses a priori
   (Diagram 8.4) dihitung, bukan digambar tangan, lengkap dengan tabel uji.
3. **Matriks dwimatra**: intensi primer (diagonal) dan sekunder (baris), plus perluasan
   ke dunia takmungkin.
4. **Mathesis universalis**: heksagram Diagram 9.2.

## Gaya: Futuristic Ancient Sacred (Rev II)

Dibangun dengan skill `tata-letak-aplikasi` (kerangka, token spasi, lapisan HUD),
`sistem-visual-empat-teori` (rasa, warna, cahaya), dan `merek-mxm` (monogram dan lockup).

- Palet MXM: tinta `#0B0907`, krim `#EFE2C9`, abu hangat `#A39486`, oranye `#FB6A0A`
  sebagai satu-satunya aksen. Kategori: lapis (metafisika), verdigris (epistemologi),
  emas waspada (catatan kritis).
- Huruf: Cinzel (inskripsi, angka Romawi) + Inter (teks, label); JetBrains Mono hanya kode dekoratif.
- Ornamen hanya di bingkai: emblem Bunga Kehidupan + heksagram, takik 45°, kisi 50 unit
  yang sejajar dengan grid peta, penanda bidik. Semua elemen `.orn` hilang dengan
  `<html data-ornamen="mati">` dan halaman tetap utuh.
- Audit: `audit_layout.py` di 320–1920 px untuk keempat tampilan dan mode tanpa ornamen,
  FAIL 0; satu-satunya WARN adalah Google Fonts yang tak terjangkau dari lingkungan uji luring.

## Pembagian kerja

| Bagian | Isi |
| --- | --- |
| `logika.py` | Mesin logika Belnap–Dunn: nilai t, f, b, n; uji validitas, keterpikiran, relasi akses; verifikasi brute force (build gagal bila klaim tak terbukti). |
| `konten.py` | Simpul, relasi, urutan tur, teks spektrum, matriks, heksagram. Tambah simpul baru di sini. |
| `build.py` | Hitung data, jalankan `tsc`, rakit `site/`. |
| `src/*.ts` | Antarmuka TypeScript + D3: `peta.ts`, `spektrum.ts`, `dwimatra.ts`, `mathesis.ts`, `main.ts`. |
| `template.html` | HTML dan CSS. |

## Deploy dari Termux

Halaman jadi (`index.html` + `js/`) sudah ada di akar repo, jadi Termux tidak perlu
TypeScript atau Python untuk deploy.

```
termux-setup-storage                 # sekali saja
pkg install git gh unzip
cd ~ && unzip -o ~/storage/downloads/peta-semesta-logika.zip
cd peta-semesta-logika
bash deploy.sh
```

`deploy.sh` memastikan `gh` login sebagai Masalikov-1, commit, membuat repo publik
`Masalikov-1/peta-semesta-logika` (atau push saja bila sudah ada), menyalakan GitHub Pages
dari `main` folder akar, lalu menunggu build dan memeriksa situsnya. Jalankan lagi kapan saja
untuk deploy ulang. Nama repo lain: `bash deploy.sh nama-lain`.

Situs: https://masalikov-1.github.io/peta-semesta-logika/

## Membangun ulang setelah mengedit

Butuh Python 3.10+, TypeScript (`tsc`), dan `@types/d3` di `node_modules`
(`npm i -D typescript @types/d3 d3`).

```
python3 build.py            # tulis index.html + js/ di akar repo (D3 dari cdnjs)
python3 build.py --lokal    # sama, plus vendor/d3 untuk uji tanpa jaringan (tidak di-commit)
python3 -m http.server      # buka http://localhost:8000
```

Halaman memakai modul ES, jadi buka lewat server, bukan langsung sebagai file.
Setelah build, `bash deploy.sh` lagi.

## Menambah halaman baru

Bagian yang belum terbaca (hlm. 406–443, termasuk §8.4.2) cukup ditambahkan ke
`SIMPUL`, `RELASI`, dan `TUR` di `konten.py`. `build.py` memeriksa bahwa setiap
simpul punya tempat sendiri dan masuk tur.
