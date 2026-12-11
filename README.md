# MediLens — Platform Edukasi & Ensiklopedia Antibiotik

> **"Kenali Obat, Pahami Manfaatnya!"**  
> Struktur file **Frontend** dan **Backend** terpisah, namun dapat dijalankan langsung **hanya dengan satu server / satu perintah**.

---

## 🌐 Akses Beda Jaringan (Cloudflare Public Tunnel)

Untuk melakukan pengujian atau presentasi pada **perangkat lain (HP, tablet, laptop teman) yang menggunakan jaringan berbeda (misal: paket data / 4G / Wi-Fi lain)**:

### Cara Menjalankan:
Cukup **klik ganda (double-click)** file:
👉 **`share-cloudflare.bat`**

File ini secara otomatis:
1. Menjalankan server lokal MediLens di latar belakang (`port 8000`).
2. Menghubungkan ke **Cloudflare Tunnel** resmi (gratis, aman, HTTPS terenkripsi tanpa perlu registrasi akun).
3. Menampilkan link publik Cloudflare berformat:  
   `https://[nama-acak].trycloudflare.com`

> Salin link tersebut dan langsung buka di browser HP atau perangkat lain mana saja!

---

## 📁 Struktur File Terpisah

File kode frontend dan backend dipisahkan secara rapi ke dalam folder masing-masing:

```text
Antibiotik/
├── frontend/                      # 🔵 SEMUA FILE FRONTEND TERPISAH DI SINI
│   ├── index.html                 # Antarmuka SPA lengkap (Beranda, Edukasi, Pencarian, Favorit, Profil)
│   ├── css/                       # File stylesheet
│   └── js/
│       ├── api.js                 # API consumer service (otomatis mengarah ke relative endpoint /api)
│       ├── storage.js             # LocalStorage manager (Favorit, Riwayat, Catatan Alergi)
│       └── app.js                 # Router hash & komponen reaktif Alpine.js
│
├── backend/                       # 🟢 SEMUA FILE BACKEND TERPISAH DI SINI
│   ├── app/
│   │   ├── Http/Controllers/Api/  # AntibioticApiController.php (Handler data API)
│   │   └── Models/                # Model Eloquent Medicine.php & DosageForm.php
│   ├── config/cors.php            # Konfigurasi CORS
│   ├── database/                  # Migrations & Seeders data obat lengkap
│   ├── routes/
│   │   ├── api.php                # REST API Endpoints (/api/home, /api/medicines, dll)
│   │   └── web.php                # Web delivery router yang mengalirkan frontend
│   └── tests/                     # 9 Automated PHPUnit Tests (100% Pass)
│
├── docs/                          # 📄 DOKUMEN PERENCANAAN
│   ├── PRD.md                     # Product Requirements Document
│   ├── WIREFRAME.md               # Sketsa Wireframe & Tata Letak
│   └── BLUEPRINT.md               # Blueprint Sistem & Arsitektur
│
├── share-cloudflare.bat           # 🚀 Skrip 1-klik untuk akses publik beda jaringan
└── artisan                        # Runner terpadu di root direktori
```

---

## 🚀 Cara Menjalankan Lokal (Cukup Satu Perintah)

### Opsi 1: Lewat Terminal (Built-in Server)
Buka terminal langsung di folder utama `Antibiotik`:
```bash
php artisan serve
```
Buka peramban di:  
👉 **`http://127.0.0.1:8000`**

### Opsi 2: Lewat Laragon (Virtual Host Otomatis)
Proyek ini sudah terhubung ke direktori virtual host Laragon (`C:\laragon\www\antibiotik`):
1. Buka aplikasi **Laragon** di komputermu.
2. Klik tombol **Start All**.
3. Buka peramban dan kunjungi:  
   👉 **`http://antibiotik.test`**
