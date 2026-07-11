# Bab 09 - Silver Bullet Model

## Tujuan Bab

Bab ini menjelaskan `Silver Bullet Model`, yaitu model ICT berbasis time window yang mencari liquidity sweep, MSS, FVG, dan target liquidity dalam periode tertentu.

## Penjelasan Sederhana

Silver Bullet bukan peluru ajaib. Namanya sering membuat pemula mengira model ini pasti menang. Padahal model ini hanya framework: tunggu liquidity diambil, tunggu struktur berubah, cari FVG, lalu targetkan liquidity terdekat.

## Penjelasan Teknis ICT

Secara teknis, Silver Bullet membutuhkan bias atau setidaknya liquidity objective sebelum window dimulai. Setup umum terdiri dari sweep BSL/SSL, displacement yang membentuk FVG, retrace ke FVG, dan delivery menuju internal/external liquidity. Time window berfungsi sebagai filter, bukan sumber arah.

## Konteks Penggunaan

Model ini dipakai di session yang aktif, terutama ketika ada target liquidity intraday yang jelas. Hindari memakainya saat market terlalu choppy, target sudah dekat, news ekstrem, atau spread melebar.

## Cara Membaca di Chart

Langkah membaca:

1. Tentukan daily bias dan liquidity objective.
2. Tandai high/low penting sebelum window.
3. Saat window aktif, tunggu sweep liquidity.
4. Tunggu MSS/displacement.
5. Tandai FVG dari displacement.
6. Tunggu retrace ke FVG.
7. Entry hanya jika target belum tercapai.

## Syarat Validasi

Valid jika terjadi dalam time window relevan, sweep jelas, displacement menembus struktur kecil, FVG fresh, target liquidity masih terbuka, dan RR layak.

## Syarat Invalidasi

Invalid jika FVG muncul tanpa sweep, price tidak retrace, target sudah tercapai, displacement gagal, atau setup muncul setelah window berakhir.

## Cara Entry

Bullish Silver Bullet: SSL disapu, MSS bullish terjadi, bullish FVG terbentuk, entry pada retrace ke FVG, SL di bawah sweep low, TP ke BSL. Bearish Silver Bullet: BSL disapu, MSS bearish, bearish FVG, entry pada retrace, SL di atas sweep high, TP ke SSL.

## Stop Loss dan Invalidation

SL diletakkan di luar sweep high/low atau di luar FVG jika struktur mendukung. Jika price menembus kembali level sweep dengan kuat atau FVG gagal total, setup invalid.

## Take Profit dan Target Liquidity

TP realistis adalah liquidity terdekat: internal high/low, EQH/EQL, PDH/PDL, atau range high/low. Jangan memaksakan TP besar jika model hanya memberi intraday scalp.

## Risk Management

Silver Bullet harus punya batas waktu dan batas trade. Jika satu setup gagal, jangan revenge dengan mencari FVG kedua dan ketiga tanpa validasi. Gunakan risiko kecil dan statistik backtesting.

## Contoh Kondisi di Chart

Bullish: dalam window NY, price menyapu intraday low, lalu membentuk M1 displacement bullish dan FVG. Retrace ke FVG memberi entry dengan target intraday high.

Bearish: London window menyapu Asia high, M5 membuat MSS bearish, lalu retrace ke FVG. Target Asia low.

## Kesalahan Umum Pemula

- Menganggap setiap FVG dalam window adalah entry.
- Tidak menentukan liquidity target sebelum window.
- Entry terlalu cepat sebelum MSS.
- Trade setelah window selesai.
- Menargetkan terlalu jauh.

## Checklist Sebelum Entry

- Apakah window aktif?
- Apakah liquidity disapu?
- Apakah MSS/displacement valid?
- Apakah FVG fresh?
- Apakah target jelas?
- Apakah RR layak?

## Checklist Pemahaman

- Saya tahu Silver Bullet butuh context.
- Saya tahu FVG bukan sinyal tunggal.
- Saya bisa menentukan SL dan TP model ini.
- Saya tahu kapan setup expired.

## Latihan Mandiri

Backtest 30 contoh Silver Bullet. Catat waktu, sweep, MSS, FVG, entry, SL, TP, dan hasil R. Masukkan juga contoh yang gagal.

## Ringkasan Bab

Silver Bullet adalah model time-based yang membutuhkan sweep, displacement, FVG, dan target. Tanpa context, model ini berubah menjadi entry acak.

## Hubungan dengan Bab Lain

Bab berikutnya membahas Turtle Soup, model yang juga memanfaatkan false breakout di high/low lama.
