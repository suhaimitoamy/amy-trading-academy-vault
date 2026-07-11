# [[Flout (CBDR dan Asian Range)]]

> [!info] Ikhtisar
> **Flout** adalah konsep pemetaan *Daily Range* tingkat lanjut dalam [[IPDA]] yang menggabungkan dua kotak konsolidasi awal hari: **[[CBDR]] (Central Bank Dealers Range)** dan **Asian Range**. Dengan menggabungkan keduanya, kita mendapatkan sebuah "kotak flout" yang menjadi dasar proyeksi deviasi standar (STDV) paling akurat untuk mengukur ujung dari pergerakan *[[Judas Swing]]* di sesi London.

## 1. Anatomi Flout

Rentang waktu untuk menentukan Flout:
1. **[[CBDR]]:** Berlangsung dari jam 14:00 EST hingga 20:00 EST. (Ini adalah masa konsolidasi bank sentral sebelum Asia dibuka penuh).
2. **Asian Range:** Berlangsung dari jam 20:00 EST hingga 00:00 EST (Midnight).

**Cara Menggambar Kotak Flout:**
* Temukan **Titik Tertinggi (High)** absolut yang terjadi antara jam 14:00 EST hingga 00:00 EST.
* Temukan **Titik Terendah (Low)** absolut yang terjadi antara jam 14:00 EST hingga 00:00 EST.
* Kotak atau area di antara titik High dan Low inilah yang disebut **Flout**.

## 2. Fungsi Utama Flout (Proyeksi London)

Dalam fase [[Power of Three (PO3)]] (AMD), kita tahu bahwa algoritma biasanya akan melakukan Manipulasi (*[[Judas Swing]]*) ke arah yang berlawanan dari *Daily Bias* sebelum tren asli dimulai.

Pertanyaannya: **Sampai harga berapa [[Judas Swing]] ini akan berhenti sebelum berbalik?**

Inilah kegunaan Flout:
1. Jika bias harian Anda adalah **Bullish**, maka algoritma akan melakukan Manipulasi *turun* di sesi London.
2. Gunakan *Fibonacci* atau alat pengukur, ukur tinggi kotak Flout (dari High ke Low).
3. Proyeksikan tinggi kotak tersebut ke bawah (1x, 2x, atau 2.5x Standard Deviation).
4. Titik proyeksi (biasanya -1.0 atau -2.0) adalah target di mana harga akan mencapai [[Optimal Trade Entry (OTE)]] atau menyentuh [[Order Block]] harian untuk berbalik arah secara dramatis membentuk *Low of the Day*.

## 3. Aturan Flout yang Sempurna

* **Ukuran Range:** Sebuah Flout dianggap ideal jika jarak antara High dan Low-nya **sempit** (tidak lebih dari 20-30 pips untuk mata uang utama). Jika rentang Flout terlalu lebar, hari tersebut berisiko menjadi hari konsolidasi (Chop) atau proyeksinya tidak akan akurat.
* **Tidak Ada Berita Asia:** Jika ada pergerakan *News* besar di sesi Asia yang merusak rentang, konsep Flout sering kali menjadi tidak valid.

> [!TIP]
> *Flout* sangat ampuh digabungkan dengan [[NYMO Bukan Level Entry|New York Midnight Open (NYMO)]]. Harga sering kali menembus NYMO dan menyelesaikan proyeksi *Flout* tepat di awal sesi London (02:00 - 04:00 AM EST).
