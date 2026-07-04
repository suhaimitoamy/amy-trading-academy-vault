# Consumer Price Index (CPI)

> [!info] Ikhtisar
> **CPI** adalah data inflasi utama yang digunakan untuk mengukur daya beli dan arah kebijakan The Fed selanjutnya. Di market, CPI memicu pergerakan sangat agresif dan searah (*one-sided*), menjadikannya salah satu rilis berita paling menguntungkan jika ditradingkan dengan benar.

## 1. Apa Itu CPI?
*Consumer Price Index* mengukur perubahan harga barang dan jasa. Biasanya dirilis di pertengahan bulan (sekitar minggu kedua atau ketiga) pada pukul **08:30 AM EST**.

## 2. Mengapa CPI Berbeda?
Dibandingkan dengan NFP atau FOMC yang sering menghasilkan pergerakan dua arah (*whipsaw*), **CPI seringkali menghasilkan pergerakan satu arah yang kuat (Trend Day)**. Algoritma [[IPDA]] menggunakan volatilitas CPI untuk mendistribusikan harga secara ekspansif menuju *[[Draw on Liquidity]]* (DOL) bulanan atau mingguan.

> [!info] Ikhtisar
> Jika inflasi rilis lebih tinggi dari perkiraan, DXY (Dollar) biasanya melesat naik, menghancurkan pasangan mata uang XXX/USD (seperti EUR/USD, GBP/USD) ke bawah.

## 3. Bagaimana Cara Mengidentifikasi Setup CPI?

Kunci dari CPI adalah **setup sebelum pukul 08:30 AM EST**.
Seringkali, algoritma akan "memadatkan" harga (konsolidasi) semalaman selama *Asian* dan *[[London Session]]*. Ini bertujuan membangun likuiditas di atas dan di bawah harga (BSL & SSL).

Pada saat jam 08:30 AM EST rilis:
1. **Manipulasi**: Harga bisa sedikit bergerak melawan tren utama untuk menyapu likuiditas jangka pendek (*London High/Low*).
2. **Ekspansi**: Segera setelah itu, harga melakukan *Repricing* masif ke arah HTF DOL.

> [!tip] Sinkronisasi DXY ([[SMT Divergence]])
> Saat CPI, selalu pantau DXY (US Dollar Index) bersebelahan dengan pair utama (EURUSD/GBPUSD). Cari **[[SMT Divergence]]** pada menit-menit awal rilis news untuk mengkonfirmasi di mana manipulasi sebenarnya terjadi.

## 4. Kriteria Eksekusi

- **Entry**:
  - Ada dua cara: *Aggressive* dan *Conservative*.
  - **Conservative (Sangat Disarankan)**: Tunggu penutupan candle 15-menit pertama (08:30 - 08:45 AM). Lihat di mana *Displacement* terjadi. Pindah ke M5, masuk saat harga me-retest FVG yang searah dengan *Displacement* tersebut (antara jam 08:45 - 09:30 AM).
  - **Aggressive (Khusus Mahir)**: Entry di *HTF POI* (misalnya H4 OB) tepat sebelum rilis berita jika arah bias makro sangat jelas dan sudah terjadi manipulasi di *[[London Session|London session]]*.
- **Invalidasi (Stop Loss)**: Letakkan SL di luar struktur manipulasi pukul 08:30 AM atau di ujung Swing terakhir sebelum rilis news.
- **Target (DOL)**: CPI sering membentuk *High/Low of the Day*. Oleh karena itu, target bisa sangat jauh. Gunakan *Weekly/Daily Liquidity* (misal: *Previous Weekly High/Low*) sebagai target utama. Jangan puas dengan 10-20 pips pada hari CPI.

> [!warning] Slippage
> Saat CPI, *spread* broker sering melebar secara ekstrim dan *slippage* rentan terjadi. Ini mempertegas alasan mengapa menunggu konfirmasi *setelah* berita rilis (Conservative Entry) jauh lebih aman daripada memasang jebakan *buy stop/sell stop* sebelum news.
