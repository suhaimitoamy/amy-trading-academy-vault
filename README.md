# Amy Trading Academy

![[chart_default_8b9c4857.svg]]


Website materi trading HTML langsung untuk GitHub Pages.

## Isi

![[chart_default_7562cf1e.svg]]

- 158 halaman materi utama
- 15 bagian materi
- 4 halaman glosarium
- Tema light clean
- Tiap materi punya halaman sendiri
- Prompt gambar ada di tiap materi
- Sistem login kode akses

## Cara generate kode akses dari GitHub

![[chart_default_12f0fa2e.svg]]

1. Upload semua file ke repository GitHub.
2. Buka tab **Actions**.
3. Jalankan workflow **Generate Access Codes**.
4. Isi jumlah kode dan prefix.
5. Setelah workflow selesai, buka artifact **generated-access-codes** untuk melihat kode asli.
6. File `data/access-codes.json` hanya menyimpan hash kode, lalu otomatis di-commit ke repo.

## Catatan keamanan

![[chart_default_18311a88.svg]]

GitHub Pages adalah static hosting. Sistem kode ini menyeleksi akses normal dan tidak menaruh kode asli di halaman. Namun untuk proteksi 100% terhadap orang teknis yang membaca source/repo publik, perlu backend/private hosting atau enkripsi konten.

## Deploy GitHub Pages

![[chart_default_133e40f2.svg]]

Workflow `Deploy GitHub Pages` sudah disiapkan. Bisa dipakai lewat GitHub Actions atau Pages settings.
