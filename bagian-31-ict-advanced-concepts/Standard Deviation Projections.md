# Standard Deviation Projections

> [!info] Ikhtisar
> Proyeksi Standar Deviasi adalah cara matematis rahasia ICT untuk menemukan sejauh mana harga akan bergerak setelah sebuah periode manipulasi atau konsolidasi selesai. Ini adalah alat pamungkas untuk menentukan "Kapan pergerakan tren ini akan berakhir?".

## Apa itu Standard Deviation Projections?
Ini adalah metode menggunakan Fibonacci Extension untuk memproyeksikan target pergerakan harga. Alih-alih menebak di mana harga berhenti, kita mengukur ukuran spesifik dari "fase manipulasi" dan melipatgandakannya menggunakan koefisien standar deviasi (-1, -1.5, -2, -2.5, -3, hingga maksimal biasanya -4).

## Mengapa Alat Ini Digunakan?
Algoritma [[IPDA]] memindahkan harga secara simetris. Jarak harga dimanipulasi keluar dari range konsolidasi sering kali sama dengan blok-blok (kelipatan) ekspansi yang akan datang. Alat ini memberikan kita titik keluar (Take Profit) presisi-tinggi sebelum pasar tiba di sana.

## Kapan & Bagaimana Mengidentifikasinya?
Proyeksi ini digunakan ketika kita memiliki dua hal:
1. **Central Bank Dealers Range ([[CBDR]]) / Asian Range** atau **Accumulation/Consolidation** apa pun yang rapi.
2. **Manipulation Phase / [[Judas Swing]]:** Harga menembus rentang konsolidasi ke satu arah (untuk memicu SL/breakout trader), lalu berbalik arah sepenuhnya.

**Langkah Menarik Fibonacci:**
- Temukan [[Swing High dan Swing Low]] dari **fase manipulasi ([[Judas Swing]])** atau rentang konsolidasi terakhir.
- Tarik Fibonacci dari Swing Low ke Swing High (jika antisipasi harga akan turun / Bearish) atau dari Swing High ke Swing Low (jika antisipasi harga akan naik / Bullish).
- Setel level Fibonacci Anda pada:
  - `-1.0` (Standar Deviasi ke-1)
  - `-1.5`
  - `-2.0` (Standar Deviasi ke-2)
  - `-2.5` (Target yang paling umum dicapai)
  - `-4.0` (Pergerakan ekstrem/maksimal)

> [!tip] Konfluensi Presisi
> Proyeksi Standard Deviation tidak berdiri sendiri. Level -2.0 atau -2.5 yang *bertepatan* dengan HTF [[Liquidity Pool]] atau HTF FVG adalah magnet sejati. Itulah [[Draw on Liquidity]] probabilitas tinggi!

## Kriteria Eksekusi
- **Entry:** Masuk menggunakan model biasa (MSS + FVG di dalam kisaran harga setelah manipulasi selesai).
- **Invalidasi (SL):** Di ujung titik manipulasi ekstrem (swing High/Low dari [[Judas Swing]]).
- **Target (DOL):** 
  - TP 1 (Parsial): Level -1.0 hingga -1.5.
  - TP Utama: Level -2.0 hingga -2.5.
  - Jika ini hari tren besar (Trending Day), pegang sisa posisi hingga level -4.0.
