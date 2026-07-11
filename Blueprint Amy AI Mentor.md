# Blueprint: Amy AI Mentor — Vault Jadi Guru Pendamping Trading

**Tujuan akhir:** Amy Trading Academy Vault berubah dari kumpulan file statis jadi asisten hidup yang bisa diajak ngobrol, baca chart, kasih bias harian, dan mengoreksi jurnal — semua pakai bahasa dan kerangka ICT/SMC versi Anda sendiri, bukan pengetahuan generik.

---

## Tech Stack Final — Versi Nol Rupiah

Semua fase di bawah pakai susunan gratis ini, tidak ada langganan berbayar:

| Komponen | Pilihan gratis | Catatan |
|---|---|---|
| Otak AI (teks + baca chart) | **Gemini API free tier** (model Flash/Flash-Lite) | Berdiri sendiri, tidak butuh Google AI Pro/Ultra — daftar API key gratis di Google AI Studio |
| Cadangan kalau Gemini kena limit | **OpenRouter free models** (mis. `qwen/qwen2.5-vl-32b-instruct:free`, `google/gemma-4-31b-it:free`) | Mendukung vision, ~20 req/menit & 200 req/hari |
| Vector DB (buat RAG vault) | **Supabase** (Postgres + pgvector, free tier) | Ingat: project di-pause otomatis kalau 7 hari tanpa aktivitas — atasi dengan 1 GitHub Actions job "ping" berkala |
| Backend/API penghubung | **Vercel** (Hobby plan, free) | Tempat kode yang manggil Gemini + Supabase jalan |
| Bot notifikasi & chat | **Telegram Bot API** | Sudah ada di sistem GAS |
| Otomasi terjadwal | **GitHub Actions** (free) + Google Apps Script (existing) | Buat trigger harian Fase 3 & 6 |

Coding-nya sendiri bisa dikerjakan pakai **Antigravity** (sudah include di Google AI Pro) — jadi proses development juga nol rupiah.

---

## 0. Prinsip Dasar Sebelum Mulai

- **Vault = sumber kebenaran (single source of truth).** Semua fitur di bawah ini narik jawaban dari isi vault, bukan dari pengetahuan umum AI. Ini yang bikin "mentor" ini beda dari chatbot ICT biasa.
- **Modular.** Setiap fase bisa berdiri sendiri. Bisa berhenti di Fase 2 dan itu sudah sangat berguna.
- **Disclaimer wajib di semua fitur:** ini alat bantu belajar & analisa, bukan sinyal "pasti profit". Penting untuk kesehatan psikologis sebagai trader.

---

## FASE 0 — Fondasi: RAG Chatbot Mentor (2-5 hari kerja)

**Apa itu:** Sistem yang mengubah semua file markdown jadi "memori" yang bisa dicari AI saat ditanya sesuatu.

**Cara kerja:**
1. Semua `.md` di-pecah per chapter (chunking).
2. Tiap chunk diubah jadi vector embedding (representasi numerik makna teks).
3. Disimpan di vector database.
4. Saat ditanya "apa bedanya [[OB Valid vs OB Palsu|OB valid vs OB palsu]]?", sistem cari 3-5 chunk paling relevan, kirim ke **Gemini API (free tier)** bareng pertanyaan → AI jawab pakai definisi vault.

**Tech stack (versi gratis):**
- Embedding: Gemini Embeddings (free tier) untuk ubah tiap chunk jadi vector.
- Vector DB: **Supabase pgvector** (free tier) — simpan & cari chunk paling relevan.
- Backend: kode penghubung (Python/Node) di-host di **Vercel** (Hobby, free).
- Interface awal: Telegram bot (sudah ada dari sistem GAS) sebelum bikin UI sendiri.
- Kalau Gemini kena rate limit: fallback otomatis ke **OpenRouter free models**.

**Output Fase 0:** Bot Telegram/WhatsApp yang bisa dikirim pertanyaan teks, jawab pakai isi vault.

---

## FASE 1 — Chart Vision Analysis (3-7 hari kerja, setelah Fase 0)

**Apa itu:** Kirim screenshot chart XAUUSD, AI baca dan analisa pakai kerangka vault (bukan analisa generik).

**Cara kerja:**
1. Screenshot chart dikirim ke **Gemini API (free tier, mendukung vision)** — atau ke OpenRouter free vision model (`qwen2.5-vl`, `gemma-4-vision`) sebagai cadangan.
2. Prompt sistem berisi ringkasan framework vault (definisi OB, FVG, liquidity, dll — versi kustom, bukan versi umum).
3. AI kasih breakdown: struktur market, POI yang kelihatan, bias sementara, dan **mengaitkan tiap istilah ke chapter vault** ("ini sesuai konsep di bagian-18, [[Body OB vs Wick OB]]").

**Catatan penting:** vision AI bisa salah baca candle kecil/chart yang terlalu ramai indikator. Ini alat bantu diskusi, bukan pengganti mata sendiri — perlu disclaimer ini ditegaskan di prompt sistem.

**Output Fase 1:** Kirim screenshot → dapat analisa terstruktur + rujukan chapter.

---

## FASE 2 — Integrasi ke Amy FX App (setelah app & Fase 0-1 siap)

**Apa itu:** Tombol "Tanya Mentor" langsung di app Amy FX.

**Cara kerja:**
- WebView app manggil backend yang sama dari Fase 0 (RAG) + Fase 1 (vision).
- User app bisa ketik pertanyaan atau upload screenshot chart dari dalam app.
- Bisa juga otomatis kirim context harga real-time XAUUSD yang sudah ada di app, jadi AI tahu "sekarang harga lagi di level berapa" tanpa user harus jelasin manual.

**Output Fase 2:** Fitur pembeda besar untuk Amy FX — bukan cuma tools, tapi ada "guru" di dalamnya.

---

## FASE 3 — Auto Daily Bias Generator (perluasan sistem GAS yang sudah ada)

**Apa itu:** Tiap pagi (jam WITA), sistem otomatis generate narasi bias harian gold.

**Cara kerja:**
1. Script (perluasan dari 5-file GAS project) ambil data: harga gold semalam, kalender ekonomi hari ini (CPI/NFP/FOMC), DXY.
2. Data ini + framework top-down vault (bagian-07) dikirim ke AI.
3. AI generate narasi: "Hari ini bias [bullish/bearish/netral] karena [alasan], watch level [X], hindari entry sebelum [kondisi]."
4. Dikirim ke Telegram, seperti reminder harian yang sudah ada sekarang.

**Output Fase 3:** Bangun tidur, sudah ada draft bias harian menunggu di Telegram — tinggal divalidasi sendiri.

---

## FASE 4 — [[Jurnal Trading]] Direview AI

**Apa itu:** Tulis atau screenshot entry jurnal, AI kasih feedback pakai bahasa vault sendiri.

**Cara kerja:**
- Input: teks jurnal atau screenshot chart + hasil trade.
- AI cek terhadap checklist yang sudah ada di vault (bagian-28, bagian-16) — apakah entry ini valid sesuai kriteria sendiri.
- Output: "Setup ini kurang memenuhi kriteria displacement (lihat bagian-18), kemungkinan ini false MSS bukan valid MSS."

**Output Fase 4:** Menutup loop belajar → praktik → review yang biasanya cuma bisa dilakukan mentor manusia.

---

## FASE 5 — Kuis & Belt System Otomatis

**Apa itu:** AI generate soal random dari tiap chapter vault, koreksi jawaban, progress belt otomatis naik.

**Cara kerja:**
- Random pilih 1 file dari vault → AI buat 3-5 soal (pilihan ganda/essay pendek) dari isi file itu.
- Jawaban dinilai AI, hasil disimpan (bisa pakai storage sederhana/Google Sheet).
- Progress belt naik otomatis berdasarkan skor kumulatif.

**Output Fase 5:** Kurikulum jadi punya "game loop" — bukan cuma baca pasif.

---

## FASE 6 (IDE LIAR) — Live Case Study Engine

**Apa itu:** Sistem yang setiap hari otomatis bikin studi kasus baru dari pergerakan gold real, dengan format sama seperti bagian-33 vault — tapi hidup dan terus bertambah.

**Cara kerja:**
1. Tiap sore/malam (setelah sesi NY tutup), script ambil data chart gold hari itu (candle H1/M15).
2. AI dikasih data ini + framework vault, diminta menulis: apa bias pagi tadi, apa yang terjadi (sweep/MSS/entry model mana yang muncul), apakah prediksi bias pagi benar atau salah, dan pelajaran apa yang bisa diambil.
3. Hasil disimpan sebagai file baru — makin lama makin jadi arsip studi kasus real yang ditulis dengan gaya sendiri, bukan studi kasus template.
4. Opsional: dikirim mingguan sebagai "rapor mingguan" — pola apa yang paling sering berhasil/gagal.

**Kenapa ini "liar":** ini pada dasarnya AI jadi rekan analis pribadi yang menulis riwayat market harian dengan framework kustom — sesuatu yang biasanya cuma bisa dilakukan trader senior yang rajin jurnal selama bertahun-tahun.

**Tantangan:** butuh sumber data harga yang reliable (candle OHLC gold), dan hasil AI harus dianggap draft — tetap perlu divalidasi, karena AI bisa salah menyimpulkan penyebab pergerakan harga (korelasi ≠ kausalitas).

---

## Ringkasan Urutan Pengerjaan (kalau dikerjakan bertahap)

| Fase | Effort | Dependency | Value |
|---|---|---|---|
| 0. RAG Chatbot | Sedang | - | Fondasi wajib |
| 1. Chart Vision | Sedang | Fase 0 | Tinggi |
| 2. Integrasi App | Sedang-Tinggi | Fase 0-1 + app existing | Tinggi |
| 3. Daily Bias Auto | Rendah-Sedang | Fase 0 + GAS existing | Tinggi (harian) |
| 4. Jurnal Review | Sedang | Fase 0 | Tinggi (belajar) |
| 5. Kuis/Belt | Sedang | Fase 0 | Sedang |
| 6. Live Case Study Engine | Tinggi | Fase 0, 3 | Sangat tinggi (jangka panjang) |

**Saran urutan realistis:** 0 → 3 → 1 → 4 → 2 → 5 → 6.

---

## Catatan Risiko & Etika

- Semua output AI (bias, review jurnal, case study) adalah **hasil pembacaan pola, bukan prediksi pasti**. Perlu selalu ditegaskan di setiap prompt sistem supaya tidak menciptakan overconfidence.
- Jangan jadikan sistem ini pengganti risk management manual — tetap pegang kendali entry/exit.
- Simpan API key dengan aman (jangan hardcode di kode yang di-share/upload ke GitHub publik).
