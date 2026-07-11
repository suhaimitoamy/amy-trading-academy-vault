# Peta Arsitektur Proyek Amy

Ringkasan teknologi dan fungsi dari **3 proyek utama** yang saling berkaitan pada ekosistem trading dan pembelajaran.

---

## 1. Obsidian Vault — Amy Trading Academy

- **Lokasi folder proyek:** `/sdcard/Download/obsidian/Amy_Trading_Academy_Vault`
- **Jenis:** Basis pengetahuan lokal berbasis Markdown
- **Teknologi utama:** Obsidian, Markdown, wikilinks
- **Fungsi:** Menyimpan materi trading SMC/ICT dari dasar hingga lanjut, jurnal harian, playbook, dan backtesting dalam bentuk catatan yang saling terhubung. Vault ini juga digunakan sebagai sumber konten untuk trainer bot.

## 2. Aplikasi Amy FX

- **Lokasi folder proyek:** `/sdcard/Download/Amy-fx`
- **Jenis:** Aplikasi Android hybrid
- **Teknologi utama:** Kotlin, Gradle, Android WebView, GitHub Actions
- **Fungsi:** Alat bantu analisis XAU/USD berbasis rules engine ICT. Fitur intinya adalah market mapping, deteksi struktur, FVG, Order Block, dan konteks sesi; disertai background scanner notifikasi untuk area entry yang sudah divalidasi.
- **Catatan penting:** Bukan AI trading, EA, atau auto-entry. Semua keputusan tetap di tangan pengguna.

## 3. Amy AI Mentor — Tutor Telegram Bot

- **Lokasi folder proyek:** `/sdcard/Download/amy-ai-mentor`
- **Jenis:** Layanan tutor berbasis chat Telegram dengan backend terpisah
- **Teknologi utama:** Telegram Bot API, Vercel Functions, TypeScript, Supabase, Gemini embeddings, RAG
- **Fungsi:** Menjawab pertanyaan trading secara kontekstual dari materi vault, menyimpan riwayat chat di Supabase, menganalisis chart/gambar dengan Gemini, dan menyajikan jawaban tutor yang terhubung dengan basis pengetahuan Amy Trading Academy.

---

## Hubungan antar Proyek

- **Amy Trading Academy** menyediakan konten utama.
- **Amy FX** memakai konsep konten tersebut sebagai rules engine untuk analisis pasar.
- **Amy AI Mentor** mengambil konten dari Amy Trading Academy untuk menjadi tutor pengguna di Telegram.
