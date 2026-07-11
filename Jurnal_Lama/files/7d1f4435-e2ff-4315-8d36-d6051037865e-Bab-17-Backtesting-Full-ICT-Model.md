# Bab 17 - Backtesting Full ICT Model

## Tujuan Bab

Bab ini menjelaskan cara menguji model ICT melalui backtesting. Tujuannya agar pembaca tidak hanya percaya pada contoh indah, tetapi mengukur apakah model punya edge.

## Penjelasan Sederhana

Backtesting adalah latihan melihat masa lalu dengan aturan yang sama. Tujuannya bukan mencari bukti bahwa konsep selalu benar, tetapi menemukan kapan konsep bekerja dan kapan gagal.

## Penjelasan Teknis ICT

Dalam Full ICT, backtesting harus mencatat model, bias, liquidity, session, sweep, displacement, PD Array, entry, SL, TP, hasil R, dan jenis error. Model seperti Silver Bullet, OTE, Turtle Soup, dan ICT 2022 harus diuji terpisah agar datanya tidak tercampur.

## Konteks Penggunaan

Gunakan backtesting sebelum demo dan live. Jangan menguji semua pair sekaligus. Pilih satu instrumen, satu session, satu model, dan periode yang cukup.

## Cara Membaca di Chart

Langkah backtesting:

1. Pilih model.
2. Pilih instrumen.
3. Pilih session.
4. Tentukan aturan entry dan invalidation.
5. Gunakan Bar Replay atau chart historis.
6. Catat semua setup yang muncul, bukan hanya yang menang.
7. Hitung win rate, average R, drawdown, dan expectancy.

## Syarat Validasi

Backtest valid jika aturan konsisten, sampel cukup, screenshot disimpan, dan contoh gagal ikut dicatat. Minimal gunakan 50 contoh awal, lebih baik 100+.

## Syarat Invalidasi

Backtest invalid jika hanya memilih contoh bagus, mengubah aturan di tengah jalan, tidak mencatat loss, atau memakai hindsight berlebihan.

## Cara Entry

Dalam backtesting, entry harus mengikuti aturan model. Misalnya untuk ICT 2022: sweep, MSS, FVG, retrace. Jika salah satu tidak ada, jangan dihitung sebagai model itu. Entry dicatat sesuai harga realistis, bukan harga sempurna yang hanya terlihat setelah kejadian.

## Stop Loss dan Invalidation

SL dicatat sesuai rule sebelum melihat hasil. Jangan menyesuaikan SL setelah tahu market hampir kena stop. Invalidation harus konsisten agar data jujur.

## Take Profit dan Target Liquidity

TP dicatat sesuai target liquidity yang direncanakan. Catat juga apakah partial digunakan. Hasil akhir harus dalam R agar bisa dibandingkan.

## Risk Management

Backtesting juga menguji risk. Catat max consecutive loss dan max drawdown. Jika model punya loss streak besar, risiko live harus lebih kecil.

## Contoh Kondisi di Chart

Contoh bullish data: Silver Bullet NY, SSL sweep, MSS bullish, entry FVG, SL 8 pip, TP 16 pip, hasil +2R.

Contoh bearish data: Turtle Soup PDH, MSS bearish gagal, SL kena, hasil -1R. Keduanya sama penting.

## Kesalahan Umum Pemula

- Hanya menyimpan setup menang.
- Mengganti rule setiap kalah.
- Tidak mencatat spread/slippage.
- Mencampur banyak model.
- Menganggap 5 contoh cukup.

## Checklist Sebelum Entry

- Model apa yang diuji?
- Aturan entry tertulis?
- SL/TP tertulis?
- Sampel cukup?
- Loss ikut dicatat?
- Hasil dihitung dalam R?

## Checklist Pemahaman

- Saya tahu backtesting harus objektif.
- Saya bisa menghitung expectancy.
- Saya tahu hasil indah tanpa data tidak cukup.
- Saya bisa membedakan good loss dan bad execution.

## Latihan Mandiri

Buat tabel 50 sampel untuk satu model. Kolom minimal: tanggal, session, bias, setup, entry, SL, TP, hasil R, catatan, screenshot.

## Ringkasan Bab

Backtesting mengubah konsep menjadi data. Tanpa backtesting, model ICT hanya keyakinan. Dengan backtesting, trader mulai tahu kapan model layak dipakai.

## Hubungan dengan Bab Lain

Bab terakhir membahas kapan tidak memakai ICT model, karena kemampuan melewati trade sama pentingnya dengan kemampuan entry.
