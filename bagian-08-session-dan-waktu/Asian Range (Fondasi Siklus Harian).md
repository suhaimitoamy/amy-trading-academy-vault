# [[Asian Range (Fondasi Siklus Harian)]]

> [!info] Ikhtisar
> Dalam hierarki [[IPDA]] harian, sesi perdagangan pertama selalu dipandang sebagai blok fondasi untuk manipulasi sisa hari itu. **Asian Range** (Rentang Asia) adalah masa konsolidasi klasik yang terjadi karena bursa Amerika dan Eropa sedang tutup, sehingga volume pasar mengering. Bagi algoritma, ini adalah waktu sempurna untuk membangun likuiditas di dua sisi (*[[Engineered Liquidity]]*).

## 1. Waktu Operasional Asian Range

*   **Waktu Mulai:** 20:00 EST (Jam 8 malam New York).
*   **Waktu Selesai:** 00:00 EST (Midnight New York).
*   **Karakteristik Visual:** Bergerak pelan, *sideways*, dan terkunci dalam rentang *[[Support]]* dan *[[Resistance]]* yang sempit (biasanya tidak lebih dari 20-30 pips untuk pasangan mata uang utama).

## 2. Menggambar Kotak Asian Range

Cara memetakan rentang ini sangat sederhana:
1.  Tandai batas waktu vertikal pada jam 20:00 EST dan 00:00 EST di *chart* Anda (M15 atau M5).
2.  Tandai Titik Tertinggi (*High*) absolut di dalam jendela waktu tersebut.
3.  Tandai Titik Terendah (*Low*) absolut di dalam jendela waktu tersebut.
4.  Gambarlah sebuah kotak persegi panjang yang membungkus *High* dan *Low* tersebut. Ini adalah kolam likuiditas Asia Anda.

## 3. Filosofi "Umpan" Algoritma

Algoritma [[IPDA]] menggunakan *Asian Range* layaknya sebuah peternakan.
Di atas *High* kotak Asia, terdapat kumpulan *Buy Stop* dari trader yang mencoba menebak *breakout* ke atas, dan *Stop Loss* dari trader yang sedang *Sell*.
Di bawah *Low* kotak Asia, terdapat *Sell Stop* dari trader *breakout* bawah, dan *Stop Loss* dari trader yang sedang *Buy*.

Tugas [[IPDA]] di sesi berikutnya (London) adalah "memanen" peternakan ini.
Jika tren harian ( *Daily Bias* ) adalah **Turun (Bearish)**, maka London akan memanipulasi harga bergerak **Naik (Bullish)** terlebih dahulu menembus *High Asian Range* (ini disebut *[[Judas Swing]]*). Tujuannya untuk membakar *Stop Loss* penjual Asia dan menjebak pembeli *breakout*. Begitu pucuk kotak Asia disapu, harga akan berbalik tajam dan melanjutkan tren turun sebenarnya.

> [!TIP]
> Aturan Emas: **Jangan pernah bertrading (membuka posisi) tepat di dalam kotak Asian Range!** Itu adalah zona pasif algoritma. Tunggu sampai London Open (02:00 EST), biarkan London menembus salah satu sisi kotak Asia secara agresif, dan masuklah pada posisi perlawanan arah (*Reversal*) tepat setelah likuiditas tersebut disapu bersih.
