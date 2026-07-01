[Beranda](../index.html) › [Bagian 14 — Backtesting dan Jurnal](index.html)

Bagian 14 — Backtesting dan Jurnal

# [[Cara Backtest Manual]]

![[chart_default_f0bec4f5.svg]]


Setelah kamu mengerti mengapa backtesting itu wajib, pertanyaan selanjutnya adalah: *"Lalu, bagaimana cara memulainya?"* Bagi pemula, tidak perlu langsung membeli perangkat lunak (software) backtesting yang mahal atau belajar coding untuk membuat robot. Cara paling efektif untuk belajar di awal adalah dengan **Backtest Manual**.

Backtest manual berarti kamu sendiri yang menggeser chart ke masa lalu, mengamati pergerakan harga satu per satu (seolah-olah sedang *live*), mencari setup sesuai dengan strategi kamu, lalu mencatat hasilnya. Proses ini sedikit memakan waktu, tapi dampaknya terhadap "jam terbang" visualmu (screen time) sangatlah luar biasa.

## Persiapan Sebelum Memulai

![[chart_default_c65b13b0.svg]]


Sebelum kamu membuka chart, pastikan tiga hal ini sudah siap:

1. **Platform Charting:** Gunakan TradingView. Kamu bisa menggunakan fitur *Bar Replay* (memotong chart masa depan) jika kamu pengguna berbayar. Jika gratisan, kamu cukup menggeser chart ke kiri secara manual dan perlahan menggesernya ke kanan dengan tombol panah (Arrow Right) di keyboard.
2. **SOP (Standard Operating Procedure) yang Jelas:** Jangan backtest hanya berdasarkan insting (feeling). Kamu harus punya aturan tertulis: Bagaimana cara menentukan arah (bias)? Apa konfirmasi entry-nya? Di mana letak SL dan TP? Jika aturannya masih mengambang, hasil backtest-mu tidak akan valid.
3. **Alat Pencatat (Jurnal):** Siapkan Spreadsheet (Excel / Google Sheets) atau minimal buku catatan kosong.

## Langkah-langkah Eksekusi Backtest Manual

![[chart_default_912430a8.svg]]


### Langkah 1: Tentukan Batas Waktu Mundur

Pilih satu pair, misalnya EURUSD. Geser chart ke masa lalu (misal 3 bulan atau 6 bulan yang lalu). Jangan pilih-pilih bulan tertentu hanya karena grafiknya terlihat bagus. Turun di tanggal acak, lalu potong chart di area tersebut menggunakan *Bar Replay* (jika ada), atau sembunyikan sisi kanan layar dengan kertas agar matamu tidak "mencuri pandang" ke masa depan.

**Peringatan:** Jika kamu sudah tahu bahwa harga akan naik (karena tidak sengaja melihat ujung chart), backtest kamu akan bias. Kamu akan tiba-tiba mencari alasan untuk "Buy" saja. Jujurlah pada diri sendiri.

### Langkah 2: Lakukan Analisa Top-Down

Mulailah dari Timeframe Besar (misalnya Daily atau H4) untuk menentukan Bias Harian. Apakah harga sedang tren naik (bullish), turun (bearish), atau ranging? Tentukan di mana area Liquidity atau [[Order Block]] yang mungkin dituju harga.

### Langkah 3: Geser Harga Candle Demi Candle

Turun ke Timeframe eksekusi kamu (misalnya M15 atau M5). Tekan panah kanan (Right Arrow) di keyboard perlahan untuk memunculkan satu per satu candle baru. Amati bagaimana harga bergerak. Perhatikan waktu (sesi trading). Ingat, jika strategi kamu hanya beroperasi di Sesi London dan New York, abaikan pergerakan di Sesi Asia.

### Langkah 4: Temukan Setup dan Ambil Keputusan

Ketika harga membentuk kriteria entry sesuai dengan SOP kamu, berhentilah menggeser chart! Gunakan *Long Position* atau *Short Position tool* di TradingView. Letakkan level Entry, Stop Loss, dan Take Profit di chart secara presisi sesuai aturanmu.

Setelah terpasang, barulah lanjutkan menggeser candle ke kanan untuk melihat apakah harga mengenai Entry kamu, lalu apakah berakhir menyentuh SL atau TP.

### Langkah 5: Catat dan Evaluasi (Journaling)

Apapun hasilnya, **catat di jurnalmu**. Jangan abaikan trade yang rugi dengan alasan, *"Ah, yang ini nggak kehitung, aku salah lihat."* Masukkan ke data!

Catat tanggal, jam, RR, hasil akhir, serta ambil *screenshot* sebelum entry dan sesudah hasilnya keluar. Kamu butuh data mentah ini untuk dievaluasi nantinya.

**Tips:** Saat manual backtest, sangat wajar jika kamu menemukan "kebingungan" di awal. "Ini masuk setup nggak ya?" Kalau kamu bingung, berarti SOP strategimu kurang spesifik. Perjelas lagi aturannya.

## Target dari Latihan Ini

![[chart_default_40602e74.svg]]


Lakukan proses ini secara berulang minimal untuk 100 kali setup (bukan 100 hari, tapi 100 kali mengambil peluang trading). Saat kamu sudah mencatat 100 *trades* dengan aturan yang persis sama, kamu baru bisa menilai apakah sistem trading tersebut layak dilanjutkan (profitable) atau harus dibuang.

Melalui [[Cara Backtest Manual]], matamu akan sangat terbiasa mengenali pola (pattern recognition). Nantinya, saat kamu melihat pergerakan harga di *live market*, otakmu secara otomatis akan merespons dengan cepat karena sudah melihat pola yang sama terbentuk berulang-ulang di masa lalu.

Materi ini dirangkum dan disusun ulang dari bahan Materi Trading Amy ZIP serta batch PDF ICT/SMC/XAUUSD yang sudah dikirim.

[← Kenapa Backtesting Wajib](../bagian-14-backtesting-dan-jurnal/02-kenapa-backtesting-wajib.html)[Daftar Materi](../daftar-materi.html)[Template Backtesting →](../bagian-14-backtesting-dan-jurnal/04-template-backtesting.html)