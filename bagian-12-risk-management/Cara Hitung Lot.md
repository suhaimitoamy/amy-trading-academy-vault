[Beranda](../index.html) › [Bagian 12 — Risk Management](index.html)

Bagian 12 — Risk Management

# [[Cara Hitung Lot]]

![[chart_default_2d8a05cd.svg]]


Oke, kamu sudah paham bahwa membatasi risiko ([[Risk per Trade]]) itu wajib, dan kamu sudah menentukan misalnya akan merisikokan maksimal 1% per trade. Pertanyaan praktis berikutnya yang pasti muncul adalah:

*"Kak Amy, kalau modalku $1.000, aku mau rugi 1% ($10) saat kena Stop Loss. Jarak dari entry ke SL-nya adalah 30 pips. Nah, waktu di aplikasi MetaTrader, aku harus ngetik lot berapa supaya ruginya pas $10?"*

Jawabannya adalah dengan melakukan **Lot Sizing** (penghitungan ukuran lot).

## Kesalahan Fatal Pemula: Menggunakan Lot "Fix"

![[chart_default_7dfd670c.svg]]


Banyak pemula malas menghitung lot. Mereka pakai aturan asal-asalan seperti, *"Pokoknya karena modalku $1.000, aku main fix di 0.10 lot terus untuk semua trade."* **Ini salah besar!**

Kenapa salah? Karena jarak Stop Loss setiap setup itu berbeda-beda. Terkadang kamu menemukan setup dengan SL sangat sempit (misalnya cuma 10 pips), di lain waktu kamu harus meletakkan SL sedikit lebih lebar (misalnya 40 pips) karena strukturnya besar. Kalau kamu menggunakan lot fix 0.10:

* Saat SL 10 pips: kamu rugi $10 (ini pas 1%).
* Tapi saat SL 40 pips: kamu akan rugi $40 (ini sudah 4%!). Risk management-mu langsung hancur.

Oleh karena itu, **ukuran lot harus selalu berubah-ubah menyesuaikan jarak SL.** Kalau SL-nya sempit, lot-nya membesar. Kalau SL-nya lebar, lot-nya mengecil. Hasil akhirnya? Jika terkena SL, kerugian dolarnya tetap sama persis (yaitu 1% atau $10).

**Analogi Feynman:** Anggap kamu mau mengisi bensin di SPBU dengan budget pasti Rp 50.000 (ini adalah Risk kamu). Kalau harga bensin lagi murah (SL sempit), kamu dapat takaran literan (Lot) yang lebih banyak. Kalau harga bensin lagi mahal (SL lebar), kamu dapat literan (Lot) yang lebih sedikit. Tapi yang jelas, kamu tetap hanya menyerahkan uang Rp 50.000 ke kasir. Literannya (Lot-nya) yang berubah, bukan budgetnya.

## Cara Manual Menghitung Lot (Paham Konsep)

![[chart_default_b2d4b90c.svg]]


Untuk pair mayor (seperti EURUSD, GBPUSD), nilai standar 1 Lot = $10 per pip pergerakan. (Catatan: Untuk XAUUSD/Emas, 1 lot = $10 per 10 tick/10 pips emas, tergantung digit broker).

Rumus dasar matematika untuk hitung lot adalah:

**Lot = (Nominal Uang yang Dirisikokan) / (Jarak SL dalam Pips x Nilai per Pip)**

Contoh Kasus:

* Modal: $1.000
* Risk: 1% = $10
* Jarak SL dari Entry: 20 Pips
* Hitungan: $10 / (20 pips x $10) = $10 / $200 = **0.05 Lot**

Jadi, kamu buka MetaTrader dan ketik **0.05 lot** untuk entry tersebut.

## Cara Otomatis dan Praktis (Wajib Dipakai)

![[chart_default_e00fce6c.svg]]


Tenang saja, di zaman modern ini kamu **tidak perlu lagi menghitung manual pakai kalkulator** seperti rumus di atas. Waktumu bisa habis dan harganya keburu lari. Gunakan cara otomatis berikut:

### 1. Menggunakan TradingView (Sangat Direkomendasikan)

Saat kamu menganalisa chart di TradingView dan menempelkan tool **Long Position** atau **Short Position**, kamu bisa mengaturnya agar otomatis menghitung lot.

1. Tarik tool Long/Short Position di chart. Pasang titik Entry, SL, dan TP-mu.
2. Double-click (klik dua kali) pada area gambar kotak Long/Short tersebut.
3. Akan muncul menu pop-up. Cari kolom **Account Size** (masukkan saldo kamu, misal 1000) dan **Risk** (masukkan persentase risk, misal 1%).
4. Lihat ke bawah menu atau lihat di tengah-tengah kotak di chart, akan muncul tulisan **Qty** (Quantity). Angka Qty itulah jumlah unit/lot yang harus kamu input di broker. (Beda broker mungkin butuh konversi satuan unit ke lot, tapi polanya sama).

### 2. Website Kalkulator Online

Buka website *MyFxBook Position Size Calculator* atau *BabyPips Position Size Calculator*. Kamu tinggal masukkan:

* Currency Pair (Misal: EURUSD)
* Account Currency (USD)
* Account Size (1000)
* Risk Ratio, % (1)
* Stop Loss, pips (20)

Klik "Calculate", dan websitenya langsung memunculkan jawaban persis lot berapa yang harus kamu gunakan.

### 3. EA / Indikator MetaTrader

Bagi pengguna MT4 atau MT5 di laptop, ada banyak indikator gratis (seperti MagicKeys versi software, atau Position Size Calculator buatan komunitas) yang jika dipasang, akan memunculkan panel otomatis di layar MT4-mu untuk langsung menghitung lot sebelum entry.

## Kesimpulan

![[chart_default_4f18b862.svg]]


Jangan pernah malas menghitung lot! Memasukkan lot sembarangan karena buru-buru (FOMO) adalah awal dari kehancuran akun. Biasakan dirimu: Lihat setup -> Pasang tool di TradingView -> Lihat angka Lot-nya -> Buka HP/MetaTrader -> Ketik lot sesuai arahan TradingView -> Entry.

Kalau kamu sudah disiplin mengatur [[Risk per Trade]] dan tahu [[Cara Hitung Lot]], maka selanjutnya kamu harus tahu kapan harus berhenti trading dalam sehari, yang akan kita bahas di **[[Daily Loss Limit]]**.

Materi ini dirangkum dan disusun ulang dari bahan Materi Trading Amy ZIP serta batch PDF ICT/SMC/XAUUSD yang sudah dikirim.

[← Risk Reward Ratio](../bagian-12-risk-management/03-risk-reward-ratio.html)[Daftar Materi](../daftar-materi.html)[Daily Loss Limit →](../bagian-12-risk-management/05-daily-loss-limit.html)