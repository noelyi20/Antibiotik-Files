# Product Requirements Document (PRD) — MediLens

**Nama Proyek:** MediLens (Ensiklopedia & Edukasi Antibiotik Interaktif)  
**Versi:** 1.0.0  
**Target Platform:** Web (Desktop, Tablet, Mobile Responsive)  
**Tujuan Proyek:** Tugas Pembuatan Website Edukasi Farmasi / Kesehatan  

---

## 1. Pendahuluan & Latar Belakang

### 1.1 Ringkasan Eksekutif
**MediLens** adalah platform web informatif dan edukatif yang didedikasikan untuk meningkatkan literasi masyarakat tentang obat antibiotik. Situs ini dirancang untuk menjawab tantangan krisis resistensi antimikroba (*Antimicrobial Resistance* / AMR) akibat penggunaan antibiotik sembarangan, tanpa resep dokter, atau tidak tuntas. 

Dengan slogan *"Kenali Obat, Pahami Manfaatnya!"*, MediLens menyediakan ensiklopedia bentuk sediaan, panduan aturan minum yang benar, edukasi pencegahan resistensi, serta mesin pencari antibiotik berbasis indikasi dan bentuk sediaan.

### 1.2 Masalah yang Diselesaikan (*Problem Statement*)
1. **Misinformasi & Over-the-counter Misuse:** Banyak masyarakat mengonsumsi antibiotik untuk penyakit virus ringan (seperti flu atau batuk biasa) tanpa resep dokter.
2. **Ketidakpatuhan Dosis:** Penghentian konsumsi antibiotik di tengah jalan saat gejala mereda, memicu mutasi bakteri menjadi kebal (*superbug*).
3. **Minimnya Literasi Sediaan Obat:** Kurangnya pemahaman mengenai perbedaan dan cara penggunaan tablet, sirup, suspensi, injeksi, hingga krim topikal.
4. **Akses Informasi Obat yang Kaku:** Sumber rujukan farmakologi sering kali terlalu teknis dan sulit dicerna masyarakat awam.

### 1.3 Tujuan Proyek (*Goals*)
- Menyajikan informasi ilmiah mengenai antibiotik dalam format yang mudah dipahami (*patient-friendly*).
- Menyediakan fitur pencarian cepat obat antibiotik populer beserta bentuk sediaan, fungsi, dan peringatan penggunaannya.
- Meningkatkan kesadaran masyarakat tentang bahaya resistensi antibiotik melalui panduan aksi konkret.
- Memberikan pengalaman pengguna (*UX*) yang bersih, modern, terpercaya, dan responsif di berbagai perangkat.

### 1.4 Batasan & Non-Tujuan (*Out of Scope*)
- MediLens **bukan** apotek daring (*e-pharmacy*): tidak melayani transaksi jual-beli obat atau pengiriman obat.
- MediLens **bukan** pengganti konsultasi medis: platform selalu menyertakan *Medical Disclaimer* bahwa diagnosa dan peresepan mutlak kewenangan dokter.
- Tidak melakukan diagnosa mandiri (*self-diagnosis tool*).

---

## 2. Pengguna Sasaran & Personas

| Persona | Deskripsi | Kebutuhan Utama |
| :--- | :--- | :--- |
| **Masyarakat Umum / Pasien** | Individu yang sedang diresepkan antibiotik atau ingin tahu aturan minum obatnya. | Bahasa sederhana, aturan dosis jelas, bahaya tidak menghabiskan obat, bentuk sediaan. |
| **Mahasiswa / Siswa Farmasi & Kesehatan** | Pelajar yang membutuhkan referensi ringkas mengenai golongan obat, mekanisme kerja, dan bentuk sediaan. | Klasifikasi golongan antibiotik, mekanisme bakterisid vs bakteriostatik, contoh obat paten/generik. |
| **Edukator / Tenaga Medis** | Tenaga kesehatan yang membutuhkan media rujukan visual saat mengedukasi pasien di klinik/puskesmas. | Infografis aturan pakai, penjelasan resistensi antibiotik yang persuasif dan mudah dipahami. |

---

## 3. Struktur Modul & Spesifikasi Fungsional

### 3.1 Halaman Beranda (*Home*)
- **Header & Navigasi Global:**
  - Logo MediLens + Brand Name.
  - Tautan Navigasi: `Beranda`, `Pencarian`, `Riwayat`, `Favorit`, `Profil`.
- **Hero Section:**
  - Judul Utama: *"Kenali Obat, Pahami Manfaatnya!"*.
  - Deskripsi singkat mengenai peran MediLens sebagai panduan tepercaya seputar antibiotik.
  - Form Pencarian Cepat: Input teks pencarian nama obat + tombol submit `Cari`.
  - Chip Pencarian Populer: Pintasan cepat satu klik ke obat umum:
    - *Amoxicillin*
    - *Azithromycin*
    - *Cefixime*
    - *Ciprofloxacin*
- **Grid Menu Informasi Utama (4 Kartu Edukasi):**
  1. *Pengertian dan Fungsi Antibiotik* (Mengenal cara kerja dan fungsi)
  2. *Aturan Penggunaan Antibiotik yang Benar* (Dosis tepat, habiskan sesuai resep)
  3. *Resistensi Antibiotik* (Bahaya bakteri kebal dan cara pencegahan)
  4. *Bentuk Sediaan Antibiotik* (Eksplorasi tablet, sirup, injeksi, dll.)
- **Banner Peringatan Medis (*Medical Disclaimer*):** Pernyataan hukum dan etika medis bahwa informasi ini murni edukatif.

### 3.2 Halaman Pengertian & Fungsi Antibiotik
- **Definisi:** Penjelasan apa itu antibiotik dan perbedaannya dengan obat antivirus/antijamur.
- **Fungsi Utama:** Melawan infeksi bakteri dalam tubuh manusia.
- **Cara Kerja Umum:**
  - *Bakterisid:* Membunuh bakteri secara langsung (cth. merusak dinding sel).
  - *Bakteriostatik:* Menghambat perbanyakan dan pertumbuhan bakteri agar sistem imun dapat menanganinya.
- **Jenis & Golongan Antibiotik:**
  - Penicillin (cth. Amoxicillin, Ampicillin)
  - Cephalosporin (cth. Cefixime, Ceftriaxone, Cefadroxil)
  - Macrolide (cth. Azithromycin, Erythromycin)
  - Fluoroquinolone (cth. Ciprofloxacin, Levofloxacin)
  - Tetracycline (cth. Doxycycline, Tetracycline)
  - Aminoglycoside (cth. Gentamicin, Amikacin)

### 3.3 Halaman Aturan Penggunaan Antibiotik yang Benar
- **Prinsip Utama:** Antibiotik adalah obat keras (Lingkaran Merah K) yang wajib resep dokter.
- **Aturan Dosis & Interval Waktu:** Penjelasan mengapa "3x sehari" berarti setiap 8 jam, bukan sembarang waktu makan.
- **Kewajiban Menghabiskan Obat:** Mengapa obat harus dihabiskan meskipun tubuh sudah terasa sembuh.
- **Bahaya Penggunaan Tanpa Resep / Swamedikasi:** Bahaya berbagi obat dengan keluarga, menggunakan sisa antibiotik masa lalu.
- **Hal yang Perlu Diperhatikan:**
  - Riwayat alergi (khususnya penisilin).
  - Interaksi makanan/minuman (misalnya susu/kalsium terhadap tetrasiklin, alkohol).
  - Kondisi khusus: wanita hamil, menyusui, atau gangguan fungsi ginjal/hati.

### 3.4 Halaman Resistensi Antibiotik
- **Pengertian Resistensi:** Kondisi ketika bakteri bermutasi dan tidak lagi mempan terhadap obat.
- **Penyebab Utama:** Penggunaan berlebihan, dosis tidak tuntas, penggunaan pada hewan ternak tanpa kontrol, sanitasi buruk.
- **Dampak:** Gagal pengobatan, rawat inap panjang, biaya melonjak drastis, risiko kematian meningkat.
- **Langkah Pencegahan 5 Pilar:**
  1. Jangan beli antibiotik tanpa resep dokter.
  2. Habiskan antibiotik sesuai instruksi resep.
  3. Jangan gunakan obat sisa atau membagikan ke orang lain.
  4. Rajin mencuci tangan untuk mencegah infeksi awal.
  5. Lengkapi imunisasi dan vaksinasi.

### 3.5 Halaman Bentuk Sediaan Antibiotik
6 Sediaan lengkap:
1. **Tablet:** Padat kompresi, takaran presisi. Cth: *Amoxicillin Tablet 500mg*.
2. **Kapsul:** Cangkang gelatin pelindung serbuk/cairan pahit. Cth: *Cefadroxil Kapsul 500mg*.
3. **Sirup:** Larutan manis homogen untuk anak/lansia. Cth: *Amoxicillin Sirup*.
4. **Suspensi:** Butiran padat rekonstitusi air, simpan ± 7 hari. Cth: *Cefixime Dry Syrup*.
5. **Injeksi / Infus:** Cairan steril parenteral di faskes. Cth: *Ceftriaxone Vial 1g*.
6. **Salep atau Krim:** Sediaan topikal kulit/mata. Cth: *Gentamicin Salep Kulit 0.1%*.

### 3.6 Halaman Pencarian Antibiotik
- Kolom pencarian instan nama obat.
- Filter berdasarkan bentuk sediaan & golongan.
- Kartu obat memuat gambar, nama, golongan, indikasi, bentuk sediaan, aturan penting, dan tombol *Lihat Detail*.
- Modal detail obat komprehensif.

### 3.7 Fitur Pendukung Navigasi
- **Riwayat (*History*):** Log pencarian tersimpan di browser (`localStorage`).
- **Favorit (*Bookmarks*):** Menyimpan daftar obat favorit untuk dibaca ulang.
- **Profil:** Ringkasan aktivitas dan preferensi pengguna.
