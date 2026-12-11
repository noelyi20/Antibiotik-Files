# MediLens — Frontend Standalone (SPA)

Ini adalah file frontend antarmuka pengguna (*Client-side SPA*) untuk website **MediLens** yang terpisah dari backend.

---

## 📁 Struktur File Frontend

```text
frontend/
├── index.html       # Antarmuka Single Page Application utama
├── css/             # Styling tambahan
└── js/
    ├── api.js       # Client API untuk terhubung ke http://127.0.0.1:8000/api
    ├── storage.js   # Pengelola LocalStorage untuk Favorit & Riwayat
    └── app.js       # Router hash & komponen Alpine.js
```

---

## 🚀 Cara Menjalankan Frontend

### Pilihan 1: Buka Langsung di Peramban (Tanpa Server)
Cukup **klik ganda (double click) file `index.html`** di browser Chrome, Edge, atau Firefox.
Aplikasi langsung berjalan dengan lancar!

### Pilihan 2: Menggunakan Laragon
Karena sudah dibuatkan virtual host di Laragon:
1. Buka **Laragon** dan klik **Start All**.
2. Kunjungi:  
   👉 **`http://antibiotik-frontend.test`**

### Pilihan 3: Menggunakan Live Server / Python / PHP
Di folder `frontend`, jalankan salah satu:
- VS Code Extension: Klik kanan `index.html` -> **Open with Live Server**
- Atau via terminal:
  ```bash
  npx serve .
  # atau
  python -m http.server 3000
  ```

---

## 🔗 Koneksi ke Backend
Frontend secara otomatis mengirim request ke:
`http://127.0.0.1:8000/api` (atau `http://antibiotik-backend.test/api`).
Jika backend belum dinyalakan, frontend memiliki *smart fallback* sehingga data dan navigasi tetap tampil sempurna tanpa error!
