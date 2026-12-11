# MediLens — Platform Edukasi & Ensiklopedia Antibiotik

> **"Kenali Obat, Pahami Manfaatnya!"**  
> Proyek website edukasi farmasi resmi berbasis **Laravel 13**, **Tailwind CSS**, **Alpine.js**, dan **Laragon**.

---

## 🌟 Fitur-Fitur Utama MediLens

1. **Halaman Beranda (Home):**
   - Brand MediLens & Slogan *"Kenali Obat, Pahami Manfaatnya!"*.
   - Kolom pencarian cepat obat antibiotik dengan tombol submit.
   - Pintasan chip pencarian populer: *Amoxicillin, Azithromycin, Cefixime, Ciprofloxacin*.
   - 4 Kartu Modul Informasi Utama (Pengertian, Aturan Penggunaan, Resistensi, Bentuk Sediaan).
   - Banner edukasi kritis: *"Antibiotik Hanya Bekerja Membunuh Bakteri, Bukan Virus!"*.
   - Eksplorasi 6 bentuk sediaan obat.

2. **Halaman Pengertian & Fungsi Antibiotik:**
   - Definisi ilmiah dan fungsi terapeutik antibiotik.
   - Cara kerja umum: Perbandingan **Bakterisid** (membunuh dinding sel) vs **Bakteriostatik** (menghambat sintesis protein).
   - Klasifikasi keluarga antibiotik: Penicillin, Cephalosporin, Macrolide, Fluoroquinolone, Tetracycline, dan Aminoglycoside lengkap dengan contoh obatnya.

3. **Halaman Aturan Penggunaan Antibiotik yang Benar:**
   - Prinsip 3 Pilar Emas: Wajib Resep Dokter, Disiplin Interval Waktu, Wajib Habiskan Obat.
   - Diagram simulasi pembagian dosis 24 jam (jadwal per 8 jam).
   - 4 Bahaya nyata swamedikasi (pembelian tanpa resep).
   - Hal-hal penting: riwayat alergi, interaksi kalsium susu / antasida, dan kondisi kehamilan.

4. **Halaman Resistensi Antibiotik:**
   - Penjelasan fenomena bakteri kebal (*Superbugs* / AMR).
   - Infografis alur 4 tahap terjadinya mutasi bakteri kebal akibat dosis tidak tuntas.
   - Faktor pemicu dan dampak fatal resistensi global.
   - 5 Langkah bijak pencegahan resistensi bagi masyarakat.

5. **Halaman Bentuk Sediaan Antibiotik:**
   - Katalog interaktif 6 bentuk sediaan:
     1. **Tablet** (Padat terkempa)
     2. **Kapsul** (Cangkang gelatin pelindung rasa pahit)
     3. **Sirup** (Larutan manis untuk anak/lansia)
     4. **Suspensi** (Rekonstitusi serbuk kering, simpan 7 hari)
     5. **Injeksi** (Steril parenteral faskes/rumah sakit)
     6. **Salep atau Krim** (Topikal infeksi kulit/mata)
   - Dilengkapi penjelasan, kegunaan, cara pemberian, tips penyimpanan, dan contoh obat.

6. **Halaman Pencarian & Katalog Antibiotik:**
   - Kolom input pencarian instan nama obat atau indikasi.
   - Filter bentuk sediaan (Semua, Tablet, Kapsul, Sirup, Suspensi, Injeksi, Salep).
   - Filter golongan antibiotik.
   - Kartu obat lengkap dengan label obat keras (lingkaran merah K), golongan, indikasi, dan aturan pakai.
   - **Modal Popup Interaktif:** Klik *"Lihat Detail Lengkap"* untuk membaca farmakologi, dosis acuan, kontraindikasi, dan efek samping tanpa berpindah halaman.
   - **Halaman Detail Khusus:** `/obat/{slug}` untuk setiap obat.

7. **Fitur Pendukung Navigasi:**
   - **Favorit (Bookmarks):** Menyimpan obat favorit dengan ikon bintang ke penyimpanan lokal browser (`localStorage`).
   - **Riwayat (History):** Menyimpan daftar kata kunci pencarian terakhir secara otomatis.
   - **Profil:** Ringkasan statistik database obat, koleksi obat tersimpan, dan catatan alergi pribadi pasien.

---

## 🚀 Cara Menjalankan Website

### Opsi A: Menggunakan Laragon (Sangat Mudah)
Proyek ini sudah dihubungkan secara otomatis ke direktori `C:\laragon\www\antibiotik`.
1. Buka aplikasi **Laragon**.
2. Klik tombol **Start All** (Apache / Nginx & MySQL).
3. Buka browser dan kunjungi:  
   👉 **`http://antibiotik.test`**

### Opsi B: Menggunakan Built-in Server Laravel
Jalankan perintah berikut di terminal:
```bash
php artisan serve
```
Lalu buka browser di:  
👉 **`http://localhost:8000`**

---

## 🛠️ Perintah Berguna

- **Menjalankan Unit & Feature Test:**
  ```bash
  php artisan test
  ```
- **Melakukan Seeding Ulang Database:**
  ```bash
  php artisan migrate:fresh --seed
  ```
- **Kompilasi Ulang Asset Tailwind CSS:**
  ```bash
  npm run build
  ```

---

## 📁 Dokumen Desain & Perencanaan
- [PRD.md](docs/PRD.md) — Product Requirements Document
- [WIREFRAME.md](docs/WIREFRAME.md) — Visual Layout & Sketsa Wireframe
- [BLUEPRINT.md](docs/BLUEPRINT.md) — Arsitektur Sistem & Sitemap
