# Technical Blueprint & System Architecture — MediLens

Dokumen ini menjelaskan arsitektur teknis, struktur data, diagram alur pengguna (*user flow*), sitemap, serta rancangan implementasi platform **MediLens**.

---

## 1. Rekomendasi Tech Stack & Arsitektur Sistem

- **Frontend Core:** HTML5 Semantic + Modern JavaScript (ES6+ Modules) / React + Vite.
- **Styling:** Tailwind CSS + Lucide Icons.
- **Client Storage:** Browser `localStorage` untuk fitur **Riwayat Pencarian** (*Recent Searches*) dan **Obat Favorit** (*Bookmarks*).
- **Routing:** Hash-based SPA routing (`#beranda`, `#pencarian`, `#pengertian`, `#aturan`, `#resistensi`, `#sediaan`, `#favorit`, `#riwayat`, `#profil`).

---

## 2. Peta Situs & Arsitektur Informasi (Sitemap)

```mermaid
flowchart TD
    Home["Halaman Beranda (Home)"]
    
    Home --> SearchPage["Halaman Pencarian & Filter"]
    Home --> Edu1["Edukasi 1: Pengertian & Fungsi"]
    Home --> Edu2["Edukasi 2: Aturan Penggunaan yang Benar"]
    Home --> Edu3["Edukasi 3: Resistensi Antibiotik"]
    Home --> Edu4["Edukasi 4: Bentuk Sediaan Obat"]
    
    Home --> HistoryModal["Halaman / Modal Riwayat Pencarian"]
    Home --> FavModal["Halaman / Modal Obat Favorit"]
    Home --> ProfileModal["Halaman / Modal Profil Pengguna"]

    SearchPage --> DrugDetail["Modal / Detail Lengkap Obat"]
    SearchPage --> FilterEngine["Filter Bentuk Sediaan & Golongan"]
    
    Edu4 --> SediaanDetail["Detail Bentuk Sediaan (6 Kategori)"]
```

---

## 3. Diagram Alur Pengguna (*User Flow*)

```mermaid
flowchart TD
    A["Pengguna Membuka MediLens"] --> B{"Tindakan Pengguna"}
    
    B -->|"Ketik nama obat di Search Bar"| C["Sistem Mencocokkan Data"]
    B -->|"Klik Chip Populer (mis. Amoxicillin)"| C
    B -->|"Buka Menu Pencarian & Filter Sediaan"| D["Pilih Filter (Tablet, Sirup, dll.)"]
    
    D --> C
    C --> E["Tampilkan Kartu Hasil Pencarian"]
    E --> F["Pengguna Klik 'Lihat Detail'"]
    F --> G["Buka Modal Detail Obat Komprehensif"]
    G --> H{"Pengguna Ingin Menyimpan?"}
    H -->|"Ya"| I["Simpan ke Favorit (localStorage)"]
    H -->|"Tidak"| J["Tutup Modal"]
```

---

## 4. Struktur Folder Proyek

```text
Antibiotik/
├── index.html                   # Entry point aplikasi utama
├── assets/
│   ├── css/
│   │   └── styles.css           # Styling kustom & estetika
│   ├── js/
│   │   ├── app.js               # Router SPA & inisialisasi aplikasi
│   │   ├── data.js              # Mock database obat & 6 bentuk sediaan
│   │   ├── search.js            # Logika filter & pencarian interaktif
│   │   ├── storage.js           # Pengelola riwayat & bookmark (localStorage)
│   │   └── ui.js                # Render komponen antarmuka
│   └── images/                  # Aset gambar obat & bentuk sediaan
└── docs/
    ├── PRD.md                   # Dokumen PRD
    ├── WIREFRAME.md             # Dokumen Wireframe
    └── BLUEPRINT.md             # Dokumen Blueprint Arsitektur
```

---

## 5. Roadmap Eksekusi

1. **Tahap 1:** Validasi PRD, Wireframe & Blueprint (Selesai).
2. **Tahap 2:** Setup struktur template HTML responsif, Navbar global, Footer, dan Sistem Routing SPA Hash.
3. **Tahap 3:** Implementasi Halaman Beranda (Hero, Quick chips, 4 Modul Edukasi).
4. **Tahap 4:** Implementasi 4 Halaman Edukasi Lengkap (Pengertian & Fungsi, Aturan Penggunaan, Resistensi, Bentuk Sediaan).
5. **Tahap 5:** Implementasi Halaman Pencarian & Filter Sediaan, Grid Kartu Obat, dan Modal Detail.
6. **Tahap 6:** Integrasi Riwayat, Favorit (LocalStorage), Pengujian responsif & Polish.
