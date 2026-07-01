[Beranda](../index.html) › [Bagian 07 — Bias dan Top Down](index.html)

Bagian 07 — Bias dan Top Down

# [[IRL dan ERL untuk Bias]]

![[chart_default_795749b1.svg]]


Kalau kamu sudah paham konsep likuiditas (bahwa market bergerak untuk menjemput Stop Loss orang lain sebagai bahan bakar), sekarang kita akan hubungkan konsep itu dengan Daily Bias. Untuk menentukan bias yang kuat, kita wajib paham siklus perpindahan antara **Internal Range Liquidity (IRL)** dan **External Range Liquidity (ERL)**.

Konsep ini sering disebut sebagai **Algorithmic [[Price Delivery]]** (Pengiriman Harga Berbasis Algoritma). Market itu tidak bergerak acak; dia punya mesin (algoritma) yang tugasnya memindahkan harga dari satu kolam likuiditas ke kolam likuiditas lainnya.

## Apa Itu ERL (External Range Liquidity)?

![[chart_consolidation_0d5c99ab.svg]]


ERL adalah likuiditas yang berada di batas luar sebuah struktur harga. Secara sederhana, ERL adalah pucuk (*High*) dan dasar (*Low*) dari sebuah ayunan harga (*Swing High* dan *Swing Low*). Di sinilah tempat para trader ritel biasanya meletakkan Stop Loss atau Buy/Sell Stop mereka.

* **[[Buy Side Liquidity]] (BSL):** Terletak di atas *Swing High* sebelumnya. Ini adalah target (ERL) saat market sedang *Bullish*.
* **[[Sell Side Liquidity]] (SSL):** Terletak di bawah *Swing Low* sebelumnya. Ini adalah target (ERL) saat market sedang *Bearish*.

## Apa Itu IRL (Internal Range Liquidity)?

![[chart_consolidation_2471bd0c.svg]]


IRL adalah ketidakseimbangan harga yang terjadi di *dalam* jangkauan ayunan tersebut (di antara *Swing High* dan *Swing Low* terakhir). Bentuk paling umum dari IRL adalah **[[Fair Value Gap]] (FVG)**. Saat harga naik terlalu cepat, ia akan meninggalkan area kosong (FVG) di bawahnya. Area kosong ini harus diisi (rebalance) sebelum market bisa melanjutkan perjalanan naiknya.

**Rumus Emas Smart Money:** Harga akan selalu bergerak bolak-balik: **Dari IRL menuju ERL, lalu dari ERL kembali ke IRL.**

## Bagaimana IRL & ERL Menentukan Daily Bias?

![[chart_default_328ba202.svg]]


Sekarang, mari kita gunakan rumus emas di atas sebagai kompas untuk menentukan Daily Bias. Coba lihat *Daily Chart*, dan tanyakan 2 hal ini:

1. Di mana posisi harga saat ini berada?
2. Apa level yang *baru saja* disapu (diambil) oleh harga?

### Skenario 1: Harga Baru Saja Mengambil IRL (FVG)

Katakanlah market sedang dalam tren naik yang kuat. Harga baru saja turun (*pullback*) dan menyentuh sebuah FVG besar (IRL) di *Daily Chart*, lalu mulai memantul naik.

**Bias Kita: BULLISH.**

**Kenapa?** Karena setelah mengambil bensin dari dalam (IRL), tujuan ([[Draw on Liquidity]]) algoritma selanjutnya adalah menembus pucuk harga di luar sana (ERL / *Old High*). Jadi, pada hari-hari berikutnya, kita akan fokus mencari posisi *Buy* di timeframe kecil (H1/M15) sampai target ERL tersebut tersentuh.

### Skenario 2: Harga Baru Saja Menyapu ERL (Old High/Low)

Katakanlah harga baru saja melesat kencang ke atas dan berhasil menembus *Swing High* sebelumnya (menyapu ERL / BSL). Setelah menembus, bukannya lanjut naik, harga malah mulai tertahan dan membentuk *Candle Rejection* (penolakan).

**Bias Kita: BEARISH (atau Netral/Konsolidasi).**

**Kenapa?** Karena target utama (ERL) sudah tercapai. Pesta likuiditas di pucuk sudah selesai diambil oleh Smart Money. Sesuai rumus, setelah ERL diambil, harga akan mencari IRL (area FVG) di arah yang berlawanan untuk menyeimbangkan pasar. Jadi, kita bisa mencari setup *Sell* untuk menargetkan FVG (IRL) yang ada di bawah.

**Hati-hati Jebakan Breakout Trader:** Ritel trader sering tertipu saat harga menyapu ERL. Mereka melihat harga menembus *Resistance* kuat, lalu mereka langsung *Buy (Breakout Trading)*. Padahal, bagi Smart Money, itu adalah area untuk *Take Profit* atau justru mulai membuka posisi *Sell* menuju IRL!

## Kesimpulan

![[chart_default_59a0a597.svg]]


Membaca bias bukanlah menebak-nebak. Ini adalah seni mengamati dari mana harga datang dan ke mana ia akan pergi. Hubungan IRL dan ERL memberikan *framework* (kerangka berpikir) yang logis:

*"Kalau bensin di dalam (IRL) sudah diisi, saatnya ngebut ke luar (ERL). Kalau bensin di luar (ERL) sudah habis disedot, saatnya balik ke dalam (IRL) untuk isi ulang."*

Selalu gunakan *Daily Chart* untuk melihat *puzzle* ini, lalu eksekusi di timeframe yang lebih kecil.

Materi ini dirangkum dan disusun ulang dari bahan Materi Trading Amy ZIP serta batch PDF ICT/SMC/XAUUSD yang sudah dikirim.

[← Bias untuk Scalper, Day Trader, dan Swing Trader](../bagian-07-bias-dan-top-down/03-bias-untuk-scalper-daytrader-swing.html)[Daftar Materi](../daftar-materi.html)[Previous Day High dan Low →](../bagian-07-bias-dan-top-down/05-previous-day-high-low.html)