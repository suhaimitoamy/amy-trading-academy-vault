[Beranda](../index.html) › [Bagian 14 — Backtesting dan Jurnal](index.html)

Bagian 14 — Backtesting dan Jurnal

# [[Menentukan Apakah Strategi Layak]]

![[chart_default_20b03d14.svg]]


Setelah melakukan backtesting ratusan kali, mencatat di jurnal, dan menghitung Winrate serta RR, tiba saatnya untuk mengambil keputusan final: **Apakah strategi ini layak dipakai untuk mempertaruhkan uang sungguhan?**

Banyak trader yang ragu-ragu di tahap ini. Mereka terus mencari "kesempurnaan" dan merevisi strategi setiap kali menemukan kelemahan kecil, hingga akhirnya mengalami *Analysis Paralysis* (kelumpuhan analisa). Padahal, tidak ada strategi yang 100% sempurna. Yang ada hanyalah strategi yang memiliki *Positive Expectancy* (Harapan Keuntungan Positif).

## Apa Itu Positive Expectancy (Ekspektasi Positif)?

![[chart_default_d1cbe1f5.svg]]


Sebuah strategi dikatakan layak **BUKAN** karena dia tidak pernah loss, melainkan karena secara matematis, jika diulang ratusan kali, sistem tersebut akan menghasilkan uang lebih banyak daripada uang yang hilang. Inilah yang disebut *Positive Expectancy*.

Ada rumus sederhana untuk menghitung kelayakan sistemmu:

**Rumus Expectancy:**  
(Winrate x Rata-rata Profit) - (Loss Rate x Rata-rata Loss)

Misalnya, dari data backtest 100 trade, kamu merisikokan rata-rata $100 per trade (SL) dan target profit rata-rata $200 (TP). Winrate kamu adalah 40%. Maka hitungannya:

* Winrate: 40% (0.4)
* Loss Rate: 60% (0.6)
* Rata-rata Profit: $200
* Rata-rata Loss: $100

Expectancy = (0.4 x 200) - (0.6 x 100)  
Expectancy = (80) - (60) = **+$20 per trade**.

Artinya, secara matematis, **setiap kali kamu klik entry, kamu "dibayar" $20**, terlepas dari apakah trade spesifik itu nantinya menang atau kalah. Sistem ini memiliki *Positive Expectancy* dan **sangat layak digunakan!**

## Tanda-tanda Strategi Harus Dibuang (Atau Direvisi)

![[chart_default_cac07bbe.svg]]


Lalu, kapan kita harus membuang sebuah strategi? Jika perhitungan *Expectancy*-mu menghasilkan angka negatif (misal -$5 per trade), maka sistem itu akan menghancurkan akunmu secara perlahan. Selain itu, perhatikan tanda-tanda "Red Flag" berikut:

### 1. Drawdown Terlalu Besar untuk Mentalmu

Secara matematika, sistemmu mungkin profitable. Tapi jika *Historical Drawdown* (penurunan modal terparah di masa lalu) mencapai 30% - 40%, tanyakan pada dirimu sendiri: *"Apakah saya sanggup melihat uang saya berkurang 40% tanpa panik dan menutup akun?"* Jika jawabannya "Tidak", maka strategi itu tidak layak untuk **profil risikomu**, meskipun strateginya bagus. Kamu harus menurunkan lot, atau mencari strategi dengan *winrate* lebih tinggi.

### 2. Frekuensi Trade Terlalu Sedikit atau Terlalu Banyak

Jika dari backtest selama 1 tahun penuh strategi kamu hanya muncul 5 kali, maka *sample size*-nya terlalu kecil. Menunggu berbulan-bulan untuk 1 kali entry sangat tidak realistis secara psikologis. Sebaliknya, jika dalam sehari ada 20 sinyal entry, kamu berisiko tinggi terkena *overtrading* dan kelelahan mental.

### 3. Aturan Entry Terlalu Subjektif

Jika saat membaca jurnal, kamu sering berkata, *"Di sini aku buy karena perasaanku harganya sudah terlalu murah,"* maka kamu tidak punya strategi. Strategi yang layak harus **mekanis**. Maksudnya, jika kamu memberikan catatan rulismu ke orang lain, orang itu akan mengambil entry persis di titik yang sama denganmu. Jika aturannya masih "abu-abu", perbaiki SOP-nya.

## Jangan Terjebak dalam "Curve Fitting"

![[chart_default_dd976da4.svg]]


Satu kesalahan besar saat merevisi strategi adalah **Curve Fitting** (mencocok-cocokkan data). Saat kamu melihat hasil backtest-mu jelek di bulan Maret, kamu tiba-tiba menambahkan aturan: *"Oke, jangan trading di hari Selasa minggu ketiga."*

Ini adalah kebohongan statistik! Kamu mengubah aturan hanya untuk menghindari loss di masa lalu yang sudah terjadi. Padahal di masa depan, kondisi market akan selalu berbeda. Strategi yang baik harus cukup fleksibel untuk bertahan di berbagai kondisi market, bukan strategi yang diedit secara paksa agar terlihat sempurna di masa lalu.

## Kesimpulan Akhir

![[chart_default_46f650b8.svg]]


Menentukan kelayakan strategi adalah tentang menemukan keseimbangan antara **Angka (Matematika) dan Kenyamanan Diri (Psikologi)**. Jika angkanya positif, drawdown-nya bisa kamu terima tanpa kehilangan tidur di malam hari, dan aturan entry-nya jelas (mekanis), maka selamat: **Kamu sudah memiliki "Mesin Uang" (Edge) milikmu sendiri!** Langkah selanjutnya hanyalah disiplin mengeksekusinya tanpa ragu.

Materi ini dirangkum dan disusun ulang dari bahan Materi Trading Amy ZIP serta batch PDF ICT/SMC/XAUUSD yang sudah dikirim.

[← Mengukur Winrate, RR, dan Drawdown](../bagian-14-backtesting-dan-jurnal/09-mengukur-winrate-rr-drawdown.html)[Daftar Materi](../daftar-materi.html)[Dari Belajar ke Eksekusi →](../bagian-15-menjadi-trader-mandiri/01-dari-belajar-ke-eksekusi.html)