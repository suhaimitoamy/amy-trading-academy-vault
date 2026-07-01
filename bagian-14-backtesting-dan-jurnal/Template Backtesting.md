[Beranda](../index.html) › [Bagian 14 — Backtesting dan Jurnal](index.html)

Bagian 14 — Backtesting dan Jurnal

# [[Template Backtesting]]

![[chart_default_2b3118f5.svg]]


Salah satu kendala terbesar saat memulai backtesting adalah kebingungan mengenai apa saja yang harus dicatat. Jika kamu hanya mencatat "Profit $10" atau "Loss $5", data tersebut sama sekali tidak berguna untuk dianalisis di masa depan. Sebuah **[[Template Backtesting]]** yang baik harus bisa menceritakan "apa, mengapa, dan bagaimana" suatu trade dieksekusi.

Dalam bab ini, kita akan membahas kolom-kolom esensial yang wajib ada di dalam *spreadsheet* backtesting kamu. Kamu tidak harus menggunakan *software* berbayar; cukup gunakan Google Sheets, Microsoft Excel, atau Notion. Yang terpenting adalah kedisiplinanmu dalam mengisi data tersebut.

## Struktur Dasar Jurnal Backtesting

![[chart_default_5beef9e7.svg]]


Sebuah tabel backtesting setidaknya harus dibagi menjadi tiga fase: **Informasi Umum, Eksekusi, dan Hasil Akhir**. Mari kita bedah satu per satu kolom yang dibutuhkan.

### 1. Kolom Informasi Umum

Bagian ini mencatat konteks *market* saat peluang tersebut muncul. Ini sangat berguna untuk melihat pola: di waktu kapan strategimu paling sering bekerja.

* **No / ID Trade:** Angka urut (1, 2, 3...) untuk memudahkan perhitungan statistik.
* **Tanggal & Jam (Waktu Broker):** Kapan setup ini terjadi? Waktu ini penting untuk melihat sesi mana (Asia, London, New York) yang paling cocok dengan strategimu.
* **Pair / Aset:** Aset apa yang sedang kamu tes? (Misal: XAUUSD, EURUSD, BTCUSD).
* **Sesi Trading:** Tuliskan dengan jelas apakah itu Sesi London, Sesi New York, atau masa transisi (Overlap).

### 2. Kolom Eksekusi (Alasan Entry)

Bagian ini memaksa kamu untuk selalu patuh pada Standard Operating Procedure (SOP). Jika kolom ini tidak bisa diisi, berarti trade tersebut tidak valid dan tidak boleh diambil!

* **Arah (Direction):** Apakah kamu mengambil posisi Long (Buy) atau Short (Sell)?
* **Timeframe HTF Bias:** Apa bias dari Timeframe Besar? (Misal: H4 Bullish).
* **Timeframe LTF Entry:** Di Timeframe berapa kamu mengeksekusi entry? (Misal: M15 atau M5).
* **Kriteria Entry:** Tuliskan alasan singkat namun spesifik. Contoh: *"Harga menyentuh [[Order Block]] M15 setelah mengambil Asian High Liquidity, lalu membentuk konfirmasi CHoCH di M5."*

**Tips:** Jika kamu mengisi kolom "Kriteria Entry" hanya dengan kata "Feeling" atau "Kayaknya mau naik", itu tanda bahaya bahwa kamu sedang berjudi.

### 3. Kolom Parameter Risiko

Sebelum tahu apakah trade ini menang atau kalah, kamu harus mengukur risikonya.

* **Entry Price:** Harga di mana kamu masuk pasar.
* **Stop Loss (Pips/Poin):** Jarak antara Entry dan level Stop Loss. Ini berguna untuk melihat apakah rata-rata SL-mu terlalu sempit atau terlalu lebar.
* **Take Profit (Pips/Poin):** Jarak target keuntunganmu.
* **Rasio Risk:Reward (RR):** Berapa target perbandingannya? (Misal: 1:3, 1:2).

### 4. Kolom Hasil dan Visual

Inilah tempat kamu mencatat *outcome* secara jujur dan melampirkan "barang bukti".

* **Hasil Akhir (Result):** Isi dengan *Win* (Kena TP), *Loss* (Kena SL), atau *BE* (Break-Even / Balik Modal).
* **Catatan / Review:** Tulis evaluasi singkat. Contoh: *"Kena SL karena entry terlalu cepat sebelum candle konfirmasi tertutup (close)."*
* **Link Screenshot (Wajib!):** Gunakan fitur *Copy Link to Chart* di TradingView, atau gunakan aplikasi seperti Lightshot untuk menyimpan link gambar chart. Minimal simpan 2 gambar per trade: **Sebelum Hasil Keluar** dan **Sesudah Hasil Keluar**.

## Contoh Baris (Row) dalam Spreadsheet

![[chart_default_423db591.svg]]


| No | Tanggal/Jam | Pair | Sesi | Arah | Kriteria Entry | RR | Hasil | Link Gambar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 12 Ags, 14:30 WIB | EURUSD | London | Short | Sweep London High + M5 CHoCH | 1:3 | Win | [Link TV](#) |
| 2 | 12 Ags, 20:00 WIB | XAUUSD | New York | Long | M15 FVG + [[Liquidity Grab]] | 1:2 | Loss | [Link TV](#) |

  

## Kekuatan Sebuah Catatan Visual

![[chart_default_b9b57ae4.svg]]


Mencatat angka itu penting untuk menghitung persentase menang (win rate). Namun, **menyimpan Link Screenshot jauh lebih penting untuk melatih mata (Pattern Recognition)**.

Bayangkan jika kamu punya 100 gambar dari setup yang Win, dan 100 gambar dari setup yang Loss. Saat akhir minggu, kamu bisa menjejerkan semua gambar yang Win. Otakmu akan secara otomatis mencari kesamaan dari gambar-gambar tersebut. *"Oh, ternyata semua trade Win saya terjadi saat harga sudah mengambil liquidity besar."* Hal semacam ini tidak akan kamu temukan hanya dengan melihat tabel berisi angka.

Materi ini dirangkum dan disusun ulang dari bahan Materi Trading Amy ZIP serta batch PDF ICT/SMC/XAUUSD yang sudah dikirim.

[← Cara Backtest Manual](../bagian-14-backtesting-dan-jurnal/03-cara-backtest-manual.html)[Daftar Materi](../daftar-materi.html)[Forward Testing →](../bagian-14-backtesting-dan-jurnal/05-forward-testing.html)