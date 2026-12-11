# Wireframe & Visual Layout Specification — MediLens

Dokumen ini memetakan tata letak (*wireframe layout*), hierarki visual, dan rancangan antarmuka pengguna (*UI components*) untuk platform web **MediLens**.

---

## 1. Design System & Design Tokens Ringkas

- **Palet Warna:**
  - *Primary Medical:* Deep Teal (`#0D9488`) & Medical Cyan (`#06B6D4`)
  - *Dark Neutral:* Slate 900 (`#0F172A`) untuk heading, Slate 700 (`#334155`) untuk body text.
  - *Light Neutral:* Slate 50 (`#F8FAFC`) untuk background, White (`#FFFFFF`) untuk kartu.
  - *Accent & Warning:* Amber 500 (`#F59E0B`) untuk perhatian, Rose 600 (`#E11D48`) untuk peringatan resep dokter.
- **Tipografi:** Sans-serif modern (Inter / Plus Jakarta Sans / system-ui), skala H1 (32–40px), H2 (24–28px), H3 (18–20px), Body (14–16px).

---

## 2. Navigasi Global (Header & Footer)

### Header (Desktop & Mobile)
```text
+-----------------------------------------------------------------------------------------+
| [⚕ MediLens]                 [Beranda] [Pencarian] [Riwayat] [Favorit] [Profil]  [🔍 Cari]|
+-----------------------------------------------------------------------------------------+
(Mobile View: Hamburger Menu [ ☰ ] di kanan atas, Logo di kiri)
```

### Footer
```text
+-----------------------------------------------------------------------------------------+
| MediLens — Kenali Obat, Pahami Manfaatnya!                                              |
|                                                                                         |
| Menu:                       Informasi:                    Peringatan Medis:             |
| • Beranda                   • Pengertian & Fungsi         Seluruh informasi di situs ini|
| • Pencarian Obat            • Aturan Penggunaan           bersifat edukatif dan bukan   |
| • Riwayat & Favorit         • Resistensi Antibiotik       pengganti nasihat medis resmi |
|                             • Bentuk Sediaan              dokter atau apoteker.         |
| --------------------------------------------------------------------------------------- |
| © 2026 MediLens Project. Hak Cipta Dilindungi.                                           |
+-----------------------------------------------------------------------------------------+
```

---

## 3. Wireframe Halaman 1: Beranda (*Home*)

```text
+-----------------------------------------------------------------------------------------+
|                                  HERO SECTION                                           |
|                                                                                         |
|                     [ BADGE: Panduan Edukasi Antibiotik Terpercaya ]                    |
|                                                                                         |
|                             Kenali Obat, Pahami Manfaatnya!                             |
|                                                                                         |
|       Temukan informasi lengkap mengenai penggunaan antibiotik yang benar, bentuk      |
|       sediaan obat, serta pencegahan bahaya resistensi bakteri secara tepat.             |
|                                                                                         |
|   +---------------------------------------------------------------+ +-----------------+ |
|   | 🔍 Masukkan nama antibiotik (misal: Amoxicillin, Cefixime)... | |  Cari Obat ➜   | |
|   +---------------------------------------------------------------+ +-----------------+ |
|                                                                                         |
|   Pencarian Populer:                                                                    |
|   [ 💊 Amoxicillin ]   [ 💊 Azithromycin ]   [ 💊 Cefixime ]   [ 💊 Ciprofloxacin ]     |
|                                                                                         |
+-----------------------------------------------------------------------------------------+
|                              EMPAT MODUL INFORMASI UTAMA                                 |
|                                                                                         |
|  +-----------------------+ +-----------------------+ +-----------------------+ +-------+|
|  | [ 📖 Ikon Buku ]      | | [ ⏱️ Ikon Jam / Cek ] | | [ 🛡️ Ikon Perisai ]   | | [ 🧪 ]||
|  |                       | |                       | |                       | |       ||
|  | Pengertian & Fungsi   | | Aturan Penggunaan     | | Resistensi Antibiotik | | Bentuk||
|  | Antibiotik            | | yang Benar            | |                       | |Sediaan||
|  |                       | |                       | | Bahaya bakteri kebal  | |       ||
|  | Mengenal apa itu      | | Dosis tepat, interval | | obat dan 5 langkah    | | Tablet||
|  | antibiotik, spektrum, | | waktu, serta kewajiban| | pencegahan agar obat  | | sirup,||
|  | dan cara kerjanya.    | | menghabiskan obat.    | | tetap manjur.         | | injeks||
|  |                       | |                       | |                       | |       ||
|  | [ Pelajari Selengkapnya ➜ ] [ Pelajari ➜ ]      | [ Pelajari ➜ ]          | [ Baca ]||
|  +-----------------------+ +-----------------------+ +-----------------------+ +-------+|
+-----------------------------------------------------------------------------------------+
```

---

## 4. Wireframe Halaman 2: Pengertian & Fungsi Antibiotik

```text
+-----------------------------------------------------------------------------------------+
| Breadcrumb: Beranda > Edukasi > Pengertian & Fungsi Antibiotik                          |
|                                                                                         |
| 🧬 PENGERTIAN & FUNGSI ANTIBIOTIK                                                       |
| Dasar ilmiah dan prinsip farmakologis antibiotik dalam melawan infeksi bakteri.        |
+-----------------------------------------------------------------------------------------+
| [ SECTION 1: APA ITU ANTIBIOTIK? ]                                                      |
| Definisi: Senyawa spesifik pembasmi/penghambat bakteri patogen dalam tubuh manusia.    |
|                                                                                         |
| [ SECTION 2: CARA KERJA UTAMA ]                                                         |
| +-----------------------------------------+ +-----------------------------------------+ |
| | 💥 BAKTERISID (Membunuh Bakteri)         | | 🛑 BAKTERIOSTATIK (Menghambat Bakteri)  | |
| | Merusak dinding/membran sel bakteri.    | | Menghentikan reproduksi protein bakteri | |
| | Contoh: Penicillin, Cephalosporin.      | | Contoh: Azithromycin, Tetracycline.     | |
| +-----------------------------------------+ +-----------------------------------------+ |
|                                                                                         |
| [ SECTION 3: TABEL GOLONGAN & CONTOH OBAT ]                                             |
| Penicillin, Cephalosporin, Macrolide, Fluoroquinolone, Aminoglycoside.                  |
+-----------------------------------------------------------------------------------------+
```

---

## 5. Wireframe Halaman 3: Aturan Penggunaan Antibiotik yang Benar

```text
+-----------------------------------------------------------------------------------------+
| Breadcrumb: Beranda > Edukasi > Aturan Penggunaan yang Benar                            |
|                                                                                         |
| ⏰ ATURAN PENGGUNAAN ANTIBIOTIK YANG BENAR                                             |
+-----------------------------------------------------------------------------------------+
| [ TIGA PILAR UTAMA ]                                                                    |
| 1. Wajib Resep Dokter | 2. Patuhi Interval Jam (Tiap 8 jam) | 3. Habiskan Seluruhnya    |
|                                                                                         |
| [ INFOGRAFIS JADWAL DOSIS ]                                                             |
| Jam 06:00 (Dosis 1) -------> Jam 14:00 (Dosis 2) -------> Jam 22:00 (Dosis 3)           |
|                                                                                         |
| [ LARANGAN & PERINGATAN SWAMEDIKASI ]                                                   |
| Jangan simpan sisa obat | Jangan berbagi obat | Waspada alergi & interaksi makanan susu |
+-----------------------------------------------------------------------------------------+
```

---

## 6. Wireframe Halaman 4: Resistensi Antibiotik

```text
+-----------------------------------------------------------------------------------------+
| Breadcrumb: Beranda > Edukasi > Resistensi Antibiotik                                   |
|                                                                                         |
| 🛡️ RESISTENSI ANTIBIOTIK (SUPERBUGS)                                                    |
+-----------------------------------------------------------------------------------------+
| [ ALUR TERJADINYA RESISTENSI ]                                                          |
| Infeksi Bakteri -> Minum Tidak Tuntas -> Bakteri Bermutasi -> Menjadi Kebal (Superbug)  |
|                                                                                         |
| [ DAMPAK RESISTENSI ]                                                                   |
| • Terapi lini pertama gagal                                                             |
| • Masa rawat inap lebih lama di faskes                                                  |
| • Biaya pengobatan meningkat drastis                                                    |
|                                                                                         |
| [ 5 LANGKAH PENCEGAHAN ]                                                                |
| 1. Hindari beli tanpa resep                                                             |
| 2. Habiskan dosis hingga tuntas                                                         |
| 3. Tidak memakai sisa obat lalu                                                         |
| 4. Jaga kebersihan cuci tangan                                                          |
| 5. Vaksinasi teratur                                                                    |
+-----------------------------------------------------------------------------------------+
```

---

## 7. Wireframe Halaman 5: Bentuk Sediaan Antibiotik

```text
+-----------------------------------------------------------------------------------------+
| 💊 6 BENTUK SEDIAAN ANTIBIOTIK                                                          |
+-----------------------------------------------------------------------------------------+
| [ 🔘 Tablet ]      | Padat kempa, dosis presisi. Cth: Amoxicillin 500mg.               |
| [ 💊 Kapsul ]      | Gelatin pelindung serbuk/cairan pahit. Cth: Cefadroxil 500mg.      |
| [ 🍶 Sirup ]       | Larutan manis homogen untuk anak-anak. Cth: Amoxicillin Sirup.    |
| [ 🧪 Suspensi ]    | Butiran serbuk rekonstitusi air matang. Cth: Cefixime Dry Syrup.   |
| [ 💉 Injeksi ]     | Steril parenteral untuk penanganan faskes. Cth: Ceftriaxone Vial.  |
| [ 🧴 Salep/Krim ]  | Topikal kulit/mata untuk infeksi lokal. Cth: Gentamicin Salep.     |
+-----------------------------------------------------------------------------------------+
```

---

## 8. Wireframe Halaman 6: Pencarian & Katalog Obat

```text
+-----------------------------------------------------------------------------------------+
| 🔍 KATALOG & PENCARIAN OBAT ANTIBIOTIK                                                  |
| Input Search: [ Ketik nama obat...                            ] [ Cari ]                |
| Filter Sediaan: [ Semua ] [ Tablet ] [ Kapsul ] [ Sirup ] [ Suspensi ] [ Salep/Krim ]   |
|                                                                                         |
| Hasil Obat (Grid Card):                                                                 |
| +-------------------------------------------------------------------------------------+ |
| | [ Foto ]  AMOXICILLIN                        [🔴 Obat Keras] [⭐ Simpan]            | |
| |           Golongan: Penicillin                                                      | |
| |           Bentuk: Tablet, Kapsul, Sirup, Suspensi                                   | |
| |           Indikasi: Infeksi saluran napas, otitis media, gigi.                      | |
| |           [ 👁️ Lihat Detail ]                                                       | |
| +-------------------------------------------------------------------------------------+ |
+-----------------------------------------------------------------------------------------+
```
