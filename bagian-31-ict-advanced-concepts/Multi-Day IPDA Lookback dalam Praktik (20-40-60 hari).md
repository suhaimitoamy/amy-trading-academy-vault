# [[Multi-Day IPDA Lookback dalam Praktik (20-40-60 hari)]]

> [!info] Ikhtisar
> Anda mungkin telah mempelajari teori *[[IPDA Data Ranges]]*, namun banyak trader yang tidak tahu cara menarik kalendernya di dalam praktiknya sehari-hari. Algoritma [[IPDA]] diprogram dengan batas ingatan ( *Memory Limit* ). Ia tidak peduli pada *[[Support]]* yang berumur 2 tahun. Ia hanya memindai masa lalu dalam siklus berulang **20, 40, dan 60 hari perdagangan (Trading Days)**.

## 1. Makna di Balik Angka (Siklus Kalender)

Algoritma melihat waktu dalam hitungan hari kerja bursa, bukan hitungan kalender dinding (Sabtu/Minggu diabaikan).
*   **20 Hari = 1 Bulan Perdagangan (Monthly Cycle).** [[IPDA]] menggunakan 20 hari ke belakang untuk menentukan target likuiditas terdekat.
*   **40 Hari = 2 Bulan Perdagangan.** [[IPDA]] menggunakan ini untuk target menengah, mencari area *Discount/Premium* yang lebih dalam.
*   **60 Hari = 1 Kuartal Penuh (Quarterly Cycle).** Ini adalah "Ingatan Maksimal" [[IPDA]]. Setelah 60 hari berlalu, algoritma me- *reset* atau menghapus *Liquidity Pools* (Old Highs/Lows) tersebut dari daftar prioritas tertingginya.

## 2. Cara Praktis Menarik Lookback (Step-by-Step)

Jangan sekadar menebak-nebak di layar. Jadikan ini ritual harian atau mingguan Anda di *Timeframe* Daily:

1.  **Gunakan Alat Rentang Tanggal (Date Range Tool) di TradingView.**
2.  Mulai dari *candle* harian (Daily) **Hari Ini**, tarik alat pengukur tersebut ke belakang (*kiri*) sebanyak **20 bar** (*trading days*). Tandai dengan garis vertikal.
3.  Tarik lagi sebanyak **40 bar** dari hari ini. Tandai dengan garis vertikal.
4.  Tarik lagi sebanyak **60 bar** dari hari ini. Tandai dengan garis vertikal.
5.  Kini Anda memiliki 3 zona masa lalu.

## 3. Eksekusi Radar Likuiditas (Membaca Zona)

Setelah Anda memberi garis vertikal 20, 40, dan 60 hari, Anda sekarang memiliki "Penglihatan [[IPDA]]".
*   Lihatlah ke dalam zona **20-Hari** ke belakang. Di mana Puncak Tertinggi (*High*) dan Lembah Terendah (*Low*) absolutnya? Beri garis horizontal merah. **Itu adalah [[Draw on Liquidity]] Utama [[IPDA]] bulan ini.**
*   Jika target 20-hari sudah dijebol, [[IPDA]] akan langsung memutar radarnya ke zona **40-Hari**. Tandai High/Low di zona itu.
*   **Aturan Diskon Ekstrem:** Tarik garis *Fibonacci Retracement* dari titik terendah hingga titik tertinggi selama **60 Hari Terakhir** penuh. Ini akan memberikan Anda batas [[Premium dan Discount]] Makro sejati. Segala sesuatu yang berada di bawah level 50% dari rentang 60 hari ini adalah "Area Beli Murah" (*Buy Zone*) bagi institusi raksasa.

> [!WARNING] Aturan Kedaluwarsa
> Jika sebuah zona likuiditas (seperti sebuah *[[Fair Value Gap]]* Harian) telah berada di grafik Anda selama LEBIH DARI 60 HARI perdagangan dan belum pernah tersentuh, FVG itu kemungkinan besar sudah kedaluwarsa di memori [[IPDA]] tingkat satu. [[IPDA]] tidak lagi memprioritaskan FVG tersebut kecuali terjadi guncangan makro besar (*Black Swan Event*). Fokuslah mencari *[[Order Block]]* atau FVG yang baru dicetak dalam 20 hari terakhir!
