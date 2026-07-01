[Beranda](../index.html) › [Bagian 14 — Backtesting dan Jurnal](index.html)

Bagian 14 — Backtesting dan Jurnal

# [[Mengukur Winrate, RR, dan Drawdown]]

![[chart_default_3780f304.svg]]


Setelah kamu memiliki 100 data *trade* dari hasil backtesting atau [[Forward Testing]], apa yang harus dilakukan dengan data tersebut? Angka-angka mentah itu tidak akan berarti apa-apa sampai kamu menerjemahkannya menjadi tiga indikator kesehatan sistem trading: **Winrate, Risk-to-Reward (RR), dan Drawdown**. Ketiga elemen ini adalah "rapor" dari strategimu.

Sebagian besar pemula biasanya hanya peduli pada "Winrate" (seberapa sering mereka menang), lalu membuang strategi tersebut jika sering loss. Ini adalah pemikiran yang salah kaprah. Mari kita bongkar satu per satu cara mengukurnya dan mengapa ketiganya saling berhubungan erat.

## 1. Winrate (Tingkat Kemenangan)

![[chart_default_b2e390d6.svg]]


**Winrate** adalah persentase jumlah trade yang profit dibandingkan total trade. Cara menghitungnya sangat mudah:
  
*(Jumlah Trade Profit / Total Trade) x 100%*

Misalnya, dari 100 kali trade, kamu menang 40 kali dan kalah 60 kali. Maka Winrate kamu adalah **40%**.

**Mitos Terbesar:** "Saya butuh winrate 80%-90% untuk bisa untung." Ini SALAH BESAR! Banyak trader institusional sangat sukses hanya dengan winrate 35% - 45%. Mengapa? Jawabannya ada pada elemen kedua, yaitu RR.

## 2. Risk-to-Reward Ratio (RR)

![[chart_default_302c6781.svg]]


**Risk-to-Reward Ratio (RR)** adalah perbandingan antara jumlah uang yang kamu pertaruhkan (Risk) dengan jumlah uang yang kamu targetkan untuk dimenangkan (Reward).

Jika kamu merisikokan $10 (Stop Loss) untuk mendapatkan $30 (Take Profit), maka RR kamu adalah **1:3**. Artinya, satu kali kemenangan bisa menutupi tiga kali kekalahan berturut-turut!

Di sinilah keajaiban matematika trading terjadi (*Edge*). Mari kita kombinasikan Winrate dan RR dalam sebuah contoh simulasi dari 100 trade:

* **Skenario A (Trader Winrate Tinggi, RR Rendah):** Winrate 80%, RR 1:0.5 (Risk $10, Reward $5).  
  Menang: 80 trade x $5 = $400  
  Kalah: 20 trade x $10 = -$200  
  **Hasil: Untung $200.** (Meski menangnya sering, untungnya lambat).
* **Skenario B (Trader Winrate Rendah, RR Tinggi):** Winrate 40%, RR 1:3 (Risk $10, Reward $30).  
  Menang: 40 trade x $30 = $1,200  
  Kalah: 60 trade x $10 = -$600  
  **Hasil: Untung $600!** (Menangnya sedikit, tapi sekali menang panen besar).

**Penting:** Mengetahui hubungan Winrate dan RR membebaskanmu dari tekanan emosional "harus selalu benar". Kamu bisa salah lebih sering daripada benar, namun tetap berakhir dengan profit besar.

## 3. Drawdown (Penurunan Modal Maksimal)

![[chart_default_f67e6d44.svg]]


Ini adalah metrik yang paling sering diabaikan pemula, padahal ini yang menentukan apakah kamu akan stres atau santai saat trading. **Drawdown (DD)** adalah penurunan terdalam dari titik puncak saldo (balance) tertinggimu sebelum akhirnya naik kembali. Drawdown biasanya dinyatakan dalam persentase.

Misal, kamu mulai dengan saldo $1,000. Lalu kamu profit hingga $1,200. Tiba-tiba kamu mengalami kekalahan beruntun (*losing streak*) dan saldo turun menjadi $1,050, sebelum akhirnya profit lagi menjadi $1,300.

Penurunan dari $1,200 ke $1,050 adalah sebesar $150.
  
Drawdown = ($150 / $1,200) x 100% = **12.5%**.

**Mengapa Drawdown Penting?**
  
Untuk mengatur ekspektasi emosimu! Dari 100 trade hasil backtest, kamu harus melihat, *"Berapa kali sih sistem saya ini mengalami SL berturut-turut yang paling parah?"*

Jika dari data sejarah sistemmu pernah mengalami 8 kali SL berturut-turut, kamu **TIDAK BOLEH** merisikokan 5% per trade. Karena jika fase 8x SL itu datang (dan pasti akan datang), Drawdown kamu akan mencapai 40% (8 x 5%). Mayoritas orang akan hancur mentalnya jika melihat modalnya hilang 40% dan akhirnya menyerah atau balas dendam.

Tetapi jika kamu merisikokan 1% per trade, fase terburuk itu hanya akan memberimu 8% Drawdown. Kamu akan tetap tenang, dan membiarkan sisi probabilitas menangmu (Edge) bekerja di trade-trade selanjutnya.

## Kesimpulan

![[chart_default_1659aef5.svg]]


Jangan pernah menilai sebuah strategi hanya dari seberapa sering dia menebak harga dengan benar (Winrate). Nilailah dari seberapa banyak uang yang dihasilkan saat benar dibandingkan saat salah (RR), dan seberapa dalam sistem itu bisa menjatuhkan modalmu di masa-masa sulit (Drawdown). Jika ketiga pilar ini sudah kamu kuasai secara matematis, kamu secara resmi telah lulus dari fase "berjudi" dan masuk ke fase "berbisnis".

Materi ini dirangkum dan disusun ulang dari bahan Materi Trading Amy ZIP serta batch PDF ICT/SMC/XAUUSD yang sudah dikirim.

[← Review Mingguan](../bagian-14-backtesting-dan-jurnal/08-review-mingguan.html)[Daftar Materi](../daftar-materi.html)[Menentukan Apakah Strategi Layak →](../bagian-14-backtesting-dan-jurnal/10-menentukan-apakah-strategi-layak.html)