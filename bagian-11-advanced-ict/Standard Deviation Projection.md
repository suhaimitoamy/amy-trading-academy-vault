[Beranda](../index.html) › [Bagian 11 — Advanced ICT](index.html)

Bagian 11 — Advanced ICT

# [[Standard Deviation Projection]]

![[chart_default_853867d9.svg]]


Pernah bingung menentukan di mana harga akan berhenti berlari setelah terjadi *breakout* atau *reversal*? Di sinilah konsep matematika algoritma masuk. Dalam ICT, kita menggunakan **Standard Deviation (STDV)** untuk memproyeksikan target pergerakan harga.

Kita akan menggunakan alat ukur yang sudah sangat populer: **Fibonacci Retracement**. TAPI, kita tidak menggunakannya seperti trader ritel pada umumnya yang mencari pantulan di level 61.8% atau 78.6%. Kita memodifikasinya khusus untuk memproyeksikan ekstensi harga (proyeksi).

## Setting Fibonacci untuk STDV ICT

![[chart_default_7e1dd288.svg]]


Buka *setting* Fibonacci Retracement kamu di TradingView atau MT4/MT5. Hapus semua level bawaan (seperti 0.236, 0.382, dsb). Masukkan angka-angka berikut ini saja:

* **0** dan **1** (Sebagai penanda batas awal tarikan)
* **-1** atau **-1.0** (1 Standard Deviation)
* **-1.5**
* **-2** atau **-2.0** (2 Standard Deviation)
* **-2.5**
* **-4** atau **-4.0** (Maksimal ekstensi untuk pergerakan tren kuat)

*Catatan: Kamu juga bisa menggunakan angka positif seperti 2, 2.5, 4 jika kamu menarik fibo secara terbalik. Intinya, kita butuh kelipatan -1, -1.5, -2, -2.5, dan -4 dari rentang awal yang kita ukur.*

## Cara Menarik Fibo STDV

![[chart_default_2539de5b.svg]]


Kunci utama dari [[STDV Projection]] adalah: **Apa yang diukur?** Jika kamu salah menarik kotak pengukurannya (titik 0 ke 1), maka semua proyeksimu akan salah.

Ada dua "kaki" utama yang sering digunakan ICT untuk menarik STDV:

### 1. Mengukur Manipulation Leg ([[Judas Swing]])

Ini adalah cara yang paling sering digunakan, terutama saat *[[Smart Money Reversal (SMR)]]* terjadi.

* Tunggu sampai terjadi SMR dan harga telah melakukan MSS (Market Structure Shift).
* Cari kaki manipulasi terakhir (ayunan terakhir yang menyapu likuiditas sebelum harga berbalik).
* Tarik fibo dari titik tertinggi ke titik terendah (High to Low) dari kaki manipulasi tersebut.
* Level -1, -2, dan -2.5 akan muncul sebagai target di arah yang baru.

### 2. Mengukur Consolidation Box (Kotak Akumulasi)

Ini sering dipakai pada strategi *Asian Range* atau *London [[Killzone]]*.

* Tandai rentang tertinggi (High) dan terendah (Low) dari konsolidasi (misal: Asian Session).
* Tarik fibo dari High ke Low konsolidasi tersebut.
* Proyeksi STDV akan memberikan target ke mana harga akan bergerak setelah ia *breakout* dari konsolidasi tersebut.

## Konfluensi (Gabungan) adalah Segalanya

![[chart_default_23a3fb4d.svg]]


Jangan pernah menaruh posisi Sell atau Buy Limit HANYA karena harga menyentuh garis -2 STDV! Angka-angka ini adalah alat bantu matematika, bukan tembok beton.

**Cara Terbaik Menggunakannya:** Proyeksi STDV paling akurat jika level fibo tersebut "bertumpuk" (overlap) dengan HTF [[PD Array]] lainnya.

Contoh: Kamu memproyeksikan target naik dari sebuah MMBM. Garis level **-2.5 STDV** ternyata sejajar (berada di harga yang sama persis) dengan **Daily Bearish FVG** dan **Previous Week High ([[Liquidity Pool]])**. Ini adalah konfluensi tingkat dewa! Area tersebut menjadi target Take Profit yang sangat logis dan memiliki probabilitas tinggi untuk memicu pembalikan harga (reversal) berikutnya.

## Target Umum

![[chart_default_7d076ae2.svg]]


* **-2 hingga -2.5 STDV:** Ini adalah area target paling normal di mana harga sering mengambil nafas atau membalik arah dalam satu hari (Intraday). Ambil sebagian besar profitmu di sini.
* **-4 STDV:** Ini adalah target akhir. Hanya tercapai jika hari itu adalah hari *Trending* yang sangat kuat (One-sided market) atau saat ada rilis berita berdampak besar (High Impact News).

Di dua bab selanjutnya, kita akan melihat lebih detail bagaimana Standard Deviation digunakan khusus untuk membedah fase Akumulasi, Manipulasi, dan Distribusi (AMD).

Materi ini dirangkum dan disusun ulang dari bahan Materi Trading Amy ZIP serta batch PDF ICT/SMC/XAUUSD yang sudah dikirim.

[← Symmetrical Return](../bagian-11-advanced-ict/05-symmetrical-return.html)[Daftar Materi](../daftar-materi.html)[STDV Accumulation → Manipulation →](../bagian-11-advanced-ict/07-stdv-accumulation-manipulation.html)