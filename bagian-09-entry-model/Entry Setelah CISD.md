[Beranda](../index.html) › [Bagian 09 — Entry Model](index.html)

Bagian 09 — Entry Model

# [[Entry Setelah CISD]]

![[chart_default_d53a4778.svg]]


Dalam SMC dan ICT, kamu mungkin sudah sangat akrab dengan Market Structure Shift (MSS) atau Break of Structure (BOS). Namun, saat kamu ingin mendapatkan entri sniper dengan Stop Loss yang sangat tipis dan reaksi yang sangat cepat, menunggu MSS terkadang membuatmu terlambat. Di sinilah kamu perlu memahami konsep lanjutan yang disebut **[[Change in State of Delivery (CISD)]]**.

Untuk memahaminya, bayangkan algoritma market sebagai sebuah truk pengiriman barang. Sepanjang pagi, truk ini mendapat instruksi untuk terus melaju ke Utara (mengantarkan harga naik atau *buy-side delivery*). Tiba-tiba, ada telepon dari pusat: "Stop ke Utara, ganti persneling, sekarang antarkan semua barang ke Selatan!" Momen pergeseran arah pengiriman yang terjadi secara instan di dalam mesin algoritma inilah yang disebut CISD. Di chart, ini adalah titik kritis di mana institusi resmi berbalik arah.

## Perbedaan CISD dengan MSS

![[chart_default_54c44433.svg]]


Market Structure Shift (MSS) terjadi saat sebuah *Swing High* atau *Swing Low* yang valid berhasil ditembus. Masalahnya, jarak dari pucuk harga ke Swing terdekat kadang cukup jauh. Saat MSS akhirnya terjadi, harga sudah lari terlalu jauh, membuat titik entrimu tidak ideal dan Stop Loss menjadi terlalu lebar.

Sebaliknya, **CISD beroperasi di tingkat candle (mikro-struktur)**. CISD sering kali mendahului MSS, memberikanmu sinyal paling awal bahwa algoritma telah berganti gigi. Kamu tidak perlu menunggu Swing patah; kamu hanya perlu melihat bagaimana satu atau dua candle spesifik berperilaku.

## Mendeteksi CISD di Chart

![[chart_default_a72fb953.svg]]


Cara paling umum dan solid untuk mengidentifikasi CISD melibatkan candle ekstrim yang mengambil likuiditas:

* **Bullish CISD:** Terjadi ketika harga berhasil **ditutup (close body)** di *atas* titik Open dari *down-close candle* (candle merah/turun) terakhir yang menciptakan titik terendah (Lowest Low).
* **Bearish CISD:** Terjadi ketika harga berhasil **ditutup (close body)** di *bawah* titik Open dari *up-close candle* (candle hijau/naik) terakhir yang menciptakan titik tertinggi (Highest High).

Titik Open dari candle ekstrim tersebut adalah "gembok" algoritma. Begitu body candle menjebol gembok itu, arah pengiriman resmi berubah.

## Kapan Menggunakan CISD? (Konteks Adalah Segalanya)

![[chart_default_efa537a7.svg]]


Ini aturan terpenting: **Jangan mencari CISD di tengah-tengah rentang harga secara acak (random).** CISD akan menjebakmu jika digunakan tanpa konteks yang tepat.

CISD sangat mematikan ketika digunakan sebagai "Trigger" di Lower Timeframe (misalnya M5, M3, atau M1), *tepat setelah* harga menabrak area Higher Timeframe Point of Interest (HTF POI). Area HTF POI ini bisa berupa [[Fair Value Gap]] (FVG) H1, [[Order Block]] H4, atau level Liquidity harian yang sedang disapu.

Saat harga membentur dinding HTF tersebut, turunlah ke timeframe kecil, lalu cari pergantian gigi (CISD) ini.

## Langkah-Langkah Setup Entry CISD

![[chart_default_646622e1.svg]]


Berikut adalah urutan mekanikal untuk mengeksekusi entry berbasis CISD:

1. **Tunggu Tap di HTF POI:** Biarkan harga masuk dan menyentuh zona penting (seperti FVG H1/H4). Jangan menebak-nebak, biarkan harga masuk lebih dulu.
2. **Fokus pada Candle Ekstrim:** Di timeframe kecil (M1/M5), tandai candle berlawanan arah terakhir yang membentuk titik puncak atau titik lembah. Garis bawahi harga Open-nya.
3. **Tunggu Konfirmasi CISD:** Bersabarlah menunggu sebuah candle baru yang berlawanan arah mendorong harga dengan kuat dan **ditutup (close body)** melewati garis Open tadi.
4. **Tempatkan Limit Order:** Setelah CISD terkonfirmasi, batas dari candle ekstrim tersebut kini berubah sifat menjadi zona *Breaker*. Letakkan pending order di area Breaker tersebut, atau pada FVG kecil yang biasanya tercipta bersamaan dengan pergerakan CISD.
5. **Pasang Stop Loss:** Letakkan SL sedikit di luar ujung ekor dari candle ekstrim (pucuk/lembah) tersebut. Risiko kamu sekarang sangat kecil dibandingkan potensi profitnya.

**Kunci Validasi: BODY CLOSE!** CISD 100% membutuhkan penutupan badan candle (Body Close). Jika harga menembus titik Open ekstrim tersebut hanya dengan ekor (wick/shadow) lalu kembali ditarik, itu **BUKAN CISD**. Itu hanyalah sapuan likuiditas ([[Liquidity Grab]]) lanjutan, dan harga kemungkinan besar akan melanjutkan tren sebelumnya. Sabarlah menanti candle ditutup.

Materi ini dirangkum dan disusun ulang dari bahan Materi Trading Amy ZIP serta batch PDF ICT/SMC/XAUUSD yang sudah dikirim.

[← Entry di Order Block](../bagian-09-entry-model/08-entry-di-order-block.html)
[Daftar Materi](../daftar-materi.html)
[Entry Setelah Retest →](../bagian-09-entry-model/10-entry-setelah-retest.html)