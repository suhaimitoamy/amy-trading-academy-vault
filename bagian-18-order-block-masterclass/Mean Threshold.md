# Mean Threshold (MT)
> [!info] Ikhtisar
> **Mean Threshold** adalah nilai tengah atau 50% (ekuilibrium) dari sebuah [[Order Block]] (OB). Dalam teori ICT, level ini sangat krusial untuk mengukur kekuatan dari institusional order flow. Jika harga menembus level ini dengan body candle yang kuat, probabilitas setup kita mungkin mulai terancam.

## Apa itu Mean Threshold?
Mean Threshold adalah level 50% dari bayangan (shadow/wick) maupun body (tergantung jenis OB) dari sebuah **[[Order Block]]**.
Secara umum, kita mengukur dari titik tertinggi ke titik terendah dari candle [[Order Block]] tersebut dan mencari titik tengahnya.

## Mengapa Mean Threshold Penting?
[[Order Block]] mencerminkan pesanan institusi. Jika OB itu benar-benar divalidasi oleh institusi (algoritma *smart money*), mereka akan melindungi pesanan mereka. Harga boleh merespons (retest) OB tersebut, namun idealnya **tidak boleh** menembus lebih dari 50% (Mean Threshold) dari OB tersebut dengan *body candle* yang ditutup (close) melebihi batas tersebut.

## Kapan & Bagaimana Mengidentifikasinya?
1. Tarik **Fibonacci Retracement** dari titik High ke Low dari candle [[Order Block]].
2. Tandai level 0.5 (50%) sebagai Mean Threshold.
3. Amati bagaimana harga berekasi saat kembali (mitigasi) ke dalam OB tersebut.

## Kriteria Trading
- **Entry**: Bisa dilakukan saat harga menyentuh ujung terluar (Open) dari OB atau persis di area Mean Threshold untuk presisi (meminimalkan risiko).
- **Invalidasi (SL)**: *Body candle* menutup di atas (untuk Bearish OB) atau di bawah (untuk Bullish OB) Mean Threshold. SL yang lebih konservatif diletakkan sedikit di atas/bawah harga High/Low candle OB tersebut.
- **Target (DOL)**: [[Draw on Liquidity]] terdekat (BSL/SSL) atau ketidakseimbangan (FVG) pada timeframe yang lebih tinggi.

> [!tip] Pesan Mentor
> Ingat, *wicks do the damage, bodies tell the story*. Jika hanya *wick* (bayangan) yang menembus Mean Threshold, itu masih dianggap wajar (manipulasi/stop hunt). Tapi jika *body* yang tutup melewatinya, segera waspada, [[Order Block]] tersebut mungkin sudah gagal!
