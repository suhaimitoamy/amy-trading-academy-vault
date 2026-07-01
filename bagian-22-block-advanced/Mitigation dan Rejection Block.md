[Beranda](../index.html) › [Bagian 22 — Breaker, Mitigation, Rejection Advanced](index.html)

Bagian 22 — Breaker, Mitigation, Rejection Advanced

# [[Mitigation dan Rejection Block]]

![[chart_order_block_66373fa8.svg]]


Selamat datang di materi **[[Mitigation dan Rejection Block]]**. Setelah sebelumnya kita mendalami *[[Breaker Block]]* yang mematikan dan ditenagai oleh *[[Liquidity Sweep]]*, kali ini kita akan membahas dua jenis "Block" tingkat lanjut lainnya yang tidak kalah penting: **[[Mitigation Block]] (MB)** dan **[[Rejection Block]] (RB)**. Kedua konsep ini sering muncul dalam kondisi market yang berbeda dan memberikan peluang *entry* yang spesifik, terutama saat struktur harga tidak membentuk *sweep* atau saat harga merespons area likuiditas secara spesifik melalui ekor (*wick*) candle.

## Apa itu [[Mitigation Block]]?

![[chart_order_block_cf05310c.svg]]


**[[Mitigation Block]]** pada pandangan pertama terlihat sangat mirip dengan *[[Breaker Block]]*. Sama-sama merupakan [[Order Block]] yang gagal dan tertembus, yang kemudian difungsikan kembali sebagai level Support/Resistance. Namun, perbedaan krusialnya terletak pada **ketiadaan [[Liquidity Sweep]]** (sapuan likuiditas) sebelum penembusan struktur.

Pada [[Breaker Block]], sebelum *Market Structure Shift* (MSS) terjadi, harga terlebih dahulu menyapu High atau Low sebelumnya (membentuk *Higher High* di tren naik, atau *Lower Low* di tren turun) untuk menjebak *retail trader*. Sementara pada **[[Mitigation Block]]**, harga **gagal** membuat *Higher High* (membentuk *Lower High*) atau *Lower Low* (membentuk *Higher Low*) sebelum akhirnya berbalik arah dan menembus [[Order Block]].

**Catatan Amy:** Jika kamu melihat pola *Head and Shoulders* (H&S) dalam teknikal klasik, "Bahu Kiri" (Left Shoulder) yang gagal menahan harga dan tertembus turun sering kali adalah letak **[[Mitigation Block]]**. Harga gagal membuat puncak baru di "Bahu Kanan" (Right Shoulder), lalu turun memecah *neckline* dan memantul di area [[Mitigation Block]].

### Mekanika di Balik [[Mitigation Block]]

Mengapa disebut "Mitigasi"? Saat harga membuat puncakan pertama (Bahu Kiri) dan turun, institusi mungkin telah menempatkan posisi beli di sana. Ketika harga naik kembali tapi gagal membuat puncakan baru (Bahu Kanan) dan justru menukik tajam ke bawah menembus *low* sebelumnya, posisi beli institusi di puncakan pertama menjadi "terjebak" dalam kerugian (floating loss).

Institusi tidak suka merugi. Karena itu, saat tren turun mulai terbentuk, mereka akan membiarkan harga sedikit *pullback* (naik kembali) menuju area pembelian awal mereka ([[Order Block]] yang kini tertembus). Tujuannya adalah untuk **memitigasi** (mengurangi) kerugian atau keluar dari posisi *buy* pada titik impas (*break-even*), sembari menambah lebih banyak posisi *sell*. Reaksi inilah yang kita manfaatkan sebagai *entry point*.

### Cara Mengidentifikasi [[Mitigation Block]] Valid

* **Failure to Sweep:** Harga mencoba menembus High/Low sebelumnya tetapi gagal, meninggalkan *Lower High* (untuk skenario Bearish) atau *Higher Low* (untuk skenario Bullish).
* **Displacement:** Saat harga berbalik dan menembus *[[Order Block]]* (swing low/high di antara dua puncak/lembah tadi), harus terjadi penembusan yang impulsif dan cepat.
* **[[Fair Value Gap]] (FVG):** Seperti biasa, kehadiran FVG bersamaan dengan tertembusnya OB akan menambah konfirmasi probabilitas (setup A+).
* **Pullback dan Entry:** Tunggu harga kembali (pullback) ke dalam area OB yang gagal tersebut untuk melakukan entry, searah dengan penembusan struktur terbaru.

**Penting:** [[Mitigation Block]] secara probabilitas **lebih rendah** dibandingkan [[Breaker Block]], karena tidak adanya *[[Liquidity Sweep]]* berarti tidak banyak "bahan bakar" (stop loss) yang diambil oleh Smart Money. Oleh karena itu, pastikan [[Mitigation Block]] tersebut sangat sejalan dengan tren di Timeframe Besar (HTF).

## Apa itu [[Rejection Block]]?

![[chart_default_d42ba7df.svg]]


Sekarang kita beralih ke **[[Rejection Block]]**. Konsep ini sangat menarik karena fokusnya bukan pada *body* candle seperti [[Order Block]] tradisional, melainkan pada **ekor (wick/shadow) candle** di titik-titik ekstrem (puncak atau lembah).

**[[Rejection Block]]** terjadi ketika harga membentuk sebuah puncakan (High) atau lembahan (Low) dengan ekor yang sangat panjang, dan pada puncakan/lembahan berikutnya, harga terlihat seolah-olah akan menyapu ekor tersebut. Namun, alih-alih menyapu ujung ekor, harga justru **hanya menyapu area *body* candle ekstrem sebelumnya** dan langsung ditolak kuat (rejected) tepat di dalam rentang ekor panjang tersebut.

### Karakteristik [[Rejection Block]]

1. Terdapat *swing high* atau *swing low* dengan satu atau beberapa candle yang memiliki ekor (wicks) panjang. Ekor ini merepresentasikan penolakan (rejection) atau pengambilan likuiditas ekstrem.
2. Area [[Rejection Block]] digambar mulai dari **ujung body candle (harga High/Low dari body) hingga ke ujung ekor**. Ini adalah area zona bahaya bagi retail trader yang sering kali meletakkan Stop Loss sedikit di atas body.
3. Harga akan bergerak kembali menuju area ekor ini. Retail trader berasumsi harga akan menembus dan melanjutkan tren (breakout), namun Smart Money menggunakan area ekor ini untuk mengeksekusi sisa pesanan mereka.
4. Harga menyentuh atau masuk ke dalam *wick* (tanpa menembus ujung ekstremnya secara signifikan dengan body), lalu berbalik arah dengan keras.

### Bullish dan Bearish [[Rejection Block]]

* **Bearish [[Rejection Block]]:** Ditemukan di puncakan (Swing High). Area ini diambil dari harga tertinggi *body* (Close/Open) candle hingga ke ujung paling atas dari ekornya (High). Ketika harga kembali masuk ke area wick ini, kita mencari konfirmasi penolakan untuk posisi Sell.
* **Bullish [[Rejection Block]]:** Ditemukan di lembahan (Swing Low). Area ini diambil dari harga terendah *body* (Close/Open) candle hingga ke ujung paling bawah dari ekornya (Low). Ketika harga turun masuk ke area wick ini, kita mengantisipasi pantulan tajam untuk posisi Buy.

**Catatan Amy:** [[Rejection Block]] pada dasarnya adalah bentuk mikro dari "[[Liquidity Sweep]]" yang gagal menembus ujung ekstrem (ujung wick), melainkan hanya mengumpulkan pesanan (mengisi *unfilled orders*) di rentang harga antara body dan ujung wick. Ini sering kali terlihat sebagai pola *Double Top / Double Bottom* yang sedikit miring, di mana puncak kedua lebih tinggi dari body pertama tapi tidak lebih tinggi dari ekor pertama.

## Strategi Menggabungkan [[Mitigation dan Rejection Block]]

![[chart_order_block_43bcba6b.svg]]


Dalam *Smart Money Concepts*, setup terbaik terjadi saat ada beberapa konfirmasi (confluences) yang saling mendukung. Bagaimana cara kita menggunakannya di pasar?

1. **Identifikasi Narasi:** Apakah pasar sedang dalam fase tren kuat atau konsolidasi yang membentuk *failure swing* (Mitigation)? Atau pasar baru saja mencetak ekor panjang di ujung tren (Rejection)?
2. **Gambar Zona yang Tepat:** Untuk Mitigation, tarik kotak pada [[Order Block]] yang *gagal*. Untuk Rejection, tarik kotak pada *ekor (wick)* dari candle ekstrem sebelumnya.
3. **Sinkronisasi Timeframe:** Gunakan Timeframe Besar (misal H1 atau H4) untuk menggambar [[Rejection Block]]. Seringkali ekor panjang di H4 adalah sebuah pergerakan tren lengkap di M5. Saat harga kembali masuk ke ekor H4 tersebut, turunlah ke M5 untuk mencari Breaker atau [[Mitigation Block]] sebagai konfirmasi *entry*!
4. **Manajemen Risiko:** Selalu letakkan Stop Loss dengan bijak. Untuk [[Rejection Block]], Stop Loss biasanya diletakkan sedikit di luar ujung ekstrem ekor. Jika ekor tersebut tertembus dan candle ditutup (close) di luarnya, maka [[Rejection Block]] tersebut telah invalid (gagal).

Dengan menguasai **[[Mitigation Block]]** dan **[[Rejection Block]]**, kamu kini memiliki gudang senjata tambahan. Kamu tidak lagi bingung saat harga tidak melakukan *sweep* yang sempurna, atau ketika harga terlihat hanya "mengunjungi" ekor candle panjang. Kamu tahu persis di mana institusi besar beroperasi, dan di mana kamu harus meletakkan order untuk membonceng jejak mereka. Di materi selanjutnya, kita akan menggabungkan semua jenis Block ini dalam taktik *[[Block Stacking]]* untuk akurasi tingkat "sniper".

Materi ini disusun berdasarkan standar eksekusi lanjutan Smart Money Concepts (SMC) & Inner Circle Trader (ICT).

[← [[Breaker Block]] Valid](01-breaker-block-valid.html)
[Daftar Materi](../daftar-materi.html)
[Block Stacking →](03-block-stacking.html)