[Beranda](../index.html) › [Bagian 09 — Entry Model](index.html)

Bagian 09 — Entry Model

# [[Stop Loss Berdasarkan Struktur]]

![[chart_liquidity_e5bb4df4.svg]]


Banyak trader pemula menganggap Stop Loss (SL) sebagai musuh utama mereka. Di grup-grup WA sering kita dengar keluhan: *"Aduh, baru aja kena SL, eh harganya malah terbang ke arah TP. Broker curang nih, sengaja ngincer SL-ku!"* Akhirnya, saking jengkelnya sering kena "jilat" SL, mereka memutuskan untuk **tidak pakai SL sama sekali**. Dan bisa ditebak ujungnya: akun mereka berakhir dengan *Margin Call (MC)* atau ludes tak tersisa.

Mari kita ubah *mindset* itu sekarang juga. Bayangkan kamu sedang mengendarai motor berkecepatan tinggi. Apakah kamu menganggap **rem** dan **helm** sebagai musuhmu? Tentu tidak! Rem dan helm adalah pelindung nyawamu saat terjadi hal yang tidak terduga. Di dunia *trading*, Stop Loss adalah rem dan helm kamu. Pertanyaannya bukan "Apakah kita harus pakai SL?", tapi **"Di mana kita harus meletakkan SL yang benar agar tidak mudah tersenggol tanpa alasan?"**

## Kesalahan Fatal: Menentukan SL dengan Pips Tetap

![[chart_default_bc22963f.svg]]


Satu ajaran usang yang masih sering dipakai di luaran sana adalah: *"Selalu pasang SL 30 pips dari titik entry, apapun kondisinya."*

Pikirkan baik-baik: Apakah *market* (pasar) peduli dengan angka 30 pips yang kamu tentukan? Jawabannya: **Sama sekali tidak.** Market bergerak berdasarkan likuiditas, *supply*, *demand*, dan struktur harga. Market tidak tahu-menahu soal seberapa besar modal di dompetmu atau aturan 30 pips yang kamu buat-buat sendiri.

Kalau kamu menaruh SL secara sembarangan di tengah-tengah area pergerakan harga *(noise)*, sangat wajar jika posisimu tersenggol (SL hunting) sebelum harga benar-benar melesat ke target keuntunganmu. Menaruh SL dengan pips tetap ibarat menaruh tameng di tengah kerumunan musuh yang sedang berperang—sudah pasti tamengmu hancur duluan.

**Konsep Dasar:** Letakkan pelindungmu di balik benteng, bukan di tengah medan perang yang terbuka. Di *chart*, "benteng" itu adalah *Swing High* atau *Swing Low* yang membentuk struktur market.

## Mencari Titik Batal (Invalidation Point)

![[chart_default_a15bd861.svg]]


Cara profesional untuk menempatkan SL adalah dengan bertanya pada diri sendiri sebelum kamu memencet tombol entry: **"Jika harga menyentuh level X, apakah ide analisaku ini masih masuk akal?"**

Level X inilah yang kita sebut sebagai *Invalidation Point* atau titik batal. Dalam *Smart Money Concepts (SMC)*, kita bertumpu pada keutuhan struktur *Market* dan *[[Order Block]]* (OB). Jika titik benteng tersebut ditembus oleh harga, itu artinya narasi pasar sudah berubah arah. Karena analisamu sudah terbukti salah, untuk apa kamu masih menahan posisi (floating minus) di sana? Lebih baik keluar market dengan kerugian kecil (terkena SL) dan mencari peluang baru.

### 1. Penempatan SL untuk Posisi Buy (Long)

Saat kamu membuka posisi Buy berdasarkan tren yang sedang naik (bullish), kamu meyakini bahwa institusi sedang melindungi posisi mereka agar harga tidak jatuh terlalu dalam. Berikut cara menaruh SL-nya:

* **Di Bawah Swing Low Terakhir:** Ini adalah level paling logis. Jika harga ternyata turun dan menembus *Swing Low* terakhir, itu berarti terjadi *Market Structure Shift (MSS)* menjadi tren turun (bearish). Jika tren sudah berubah jadi turun, posisimu yang Buy sudah tidak valid lagi.
* **Di Bawah [[Order Block]] (OB) Bullish:** Jika kamu *entry* tepat di area *[[Fair Value Gap]] (FVG)* atau di pangkal *[[Order Block]]*, kamu bisa meletakkan SL sedikit di bawah titik terendah dari *candle* OB tersebut. Tembusnya level ini menandakan Smart Money sudah tidak tertarik melindungi *support* tersebut.

### 2. Penempatan SL untuk Posisi Sell (Short)

Sebaliknya, saat kamu mengambil posisi Sell dalam keadaan pasar sedang turun (bearish):

* **Di Atas Swing High Terakhir:** Jika harga bergerak naik melewati puncak (High) sebelumnya, berarti tren turun telah gagal. Cepat keluar dari pasar agar tidak terseret ombak naik yang baru.
* **Di Atas [[Order Block]] (OB) Bearish:** Taruh SL kamu sedikit di atas ujung tertinggi *(High)* dari *candle* OB bearish yang menjadi acuanmu.

## Wajib Memberikan Jarak Aman (Buffer)

![[chart_default_04dcb3be.svg]]


Satu hal yang sangat krusial: **Jangan pernah meletakkan garis SL pas persis di ujung titik High atau Low.**

Market sering kali membentuk ekor *candle (wick)* yang sedikit lebih panjang untuk mengambil sisa likuiditas di area ujung tersebut sebelum berbalik arah. Selain itu, kamu juga berhadapan dengan *spread* (selisih harga beli dan jual dari *broker*) yang sifatnya dinamis, terutama pada jam-jam pergantian sesi atau saat ada berita ekonomi.

Sebagai aturan emas *(rule of thumb)*: Tambahkan **1-3 pips** (atau sekitar 10-30 poin di pair Gold/XAUUSD) di luar *Swing High* atau *Swing Low* tersebut sebagai jarak aman (buffer).

## Menghitung Lot Berdasarkan Jarak SL

![[chart_default_dbdcf51d.svg]]


Nah, karena sekarang SL-mu selalu mengikuti struktur *(bukan pips tetap)*, maka jarak SL (dalam satuan pips) pada setiap posisi yang kamu buka akan berbeda-beda. Kadang jaraknya dekat (misal 15 pips), kadang sangat lebar (misal 45 pips).

Di sinilah manajemen risiko diuji. **Kamu harus merisikokan persentase modal yang tetap, bukan ukuran lot yang tetap!**

Misalnya kamu hanya rela rugi $10 di setiap transaksi. Jika jarak struktural SL-mu lebar (45 pips), kamu harus memperkecil ukuran lot (misal pakai 0.02 lot). Tapi jika jarak SL-mu sempit (15 pips), kamu bisa menggunakan lot yang agak besar (misal 0.06 lot). Dengan cara ini, baik SL berjarak jauh maupun dekat, jika terkena *Stop Loss*, kerugianmu tetap mentok di angka $10. Inilah kunci rahasia untuk bertahan puluhan tahun di pasar yang kejam.

**Penyakit Paling Berbahaya:** Jangan pernah, sekali-kali, menggeser *Stop Loss* menjauh ketika harga mulai mendekatinya, dengan harapan harga akan berbalik arah. Saat kamu menggeser SL, kamu sudah dikuasai emosi, bukan lagi logika struktur. Terima kerugian kecilmu dengan lapang dada.

Materi ini dirangkum dan disusun ulang dari bahan Materi Trading Amy ZIP serta batch PDF ICT/SMC/XAUUSD yang sudah dikirim.

[← Entry Setelah Retest](../bagian-09-entry-model/10-entry-setelah-retest.html)
[Daftar Materi](../daftar-materi.html)
[Take Profit ke Liquidity →](../bagian-09-entry-model/12-take-profit-ke-liquidity.html)