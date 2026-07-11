# Bab 13 - SMT Divergence

## Tujuan Bab

Bab ini menjelaskan `SMT Divergence`, yaitu perbedaan perilaku antara dua aset yang biasanya berkorelasi. Tujuannya agar pembaca memakai SMT sebagai konfluensi, bukan trigger tunggal.

## Penjelasan Sederhana

SMT terjadi ketika dua market yang biasanya bergerak mirip tiba-tiba tidak membuat high atau low yang sama. Perbedaan ini bisa memberi petunjuk bahwa salah satu market sedang mengambil liquidity, sementara yang lain tidak mengonfirmasi.

## Penjelasan Teknis ICT

Dalam ICT, SMT sering dipakai pada pasangan seperti EURUSD vs GBPUSD, indeks terkait, atau konteks tertentu seperti XAUUSD dengan DXY/US10Y. Bullish SMT bisa muncul ketika satu aset membuat lower low tetapi aset pembanding gagal membuat lower low. Bearish SMT bisa muncul ketika satu aset membuat higher high tetapi pembanding gagal membuat higher high.

## Konteks Penggunaan

SMT digunakan di area liquidity penting, terutama dekat high/low HTF, PDH/PDL, atau session extremes. Jangan memakai SMT pada aset yang tidak punya korelasi masuk akal atau saat correlation sedang rusak karena news spesifik.

## Cara Membaca di Chart

Langkah membaca:

1. Pilih dua aset berkorelasi.
2. Buka timeframe yang sama.
3. Tandai high/low penting pada kedua chart.
4. Cari perbedaan saat salah satu membuat high/low baru.
5. Hubungkan dengan liquidity sweep.
6. Tunggu MSS/displacement pada aset yang akan ditrade.
7. Entry tetap berdasarkan chart utama.

## Syarat Validasi

SMT valid jika muncul di area liquidity penting, aset pembanding relevan, divergence terjadi pada swing yang sebanding, dan ada confirmation structure setelahnya.

## Syarat Invalidasi

SMT invalid jika aset tidak berkorelasi, divergence muncul di tengah noise, tidak ada liquidity event, atau chart utama tidak memberi MSS/displacement.

## Cara Entry

SMT bukan entry. Untuk bullish, setelah SMT di low dan SSL sweep, tunggu MSS bullish lalu entry di FVG/OB. Untuk bearish, setelah SMT di high dan BSL sweep, tunggu MSS bearish lalu entry di retrace ke PD Array. Timeframe entry tetap mengikuti model utama.

## Stop Loss dan Invalidation

SL tidak ditentukan dari chart pembanding, tetapi dari chart yang ditrade. Untuk buy, di bawah low sweep chart utama. Untuk sell, di atas high sweep chart utama.

## Take Profit dan Target Liquidity

Target mengikuti liquidity chart utama: internal/external liquidity, PDH/PDL, EQH/EQL, atau HTF swing. SMT hanya membantu validasi arah, bukan menentukan TP final.

## Risk Management

Jangan menaikkan risiko hanya karena ada SMT. SMT meningkatkan kualitas konteks, tetapi tetap bisa gagal. Backtest SMT secara terpisah agar tahu apakah benar membantu modelmu.

## Contoh Kondisi di Chart

Bullish: EURUSD membuat lower low, GBPUSD tidak. EURUSD menyapu SSL lalu MSS bullish. Entry buy di EURUSD pada FVG dengan target internal high.

Bearish: XAUUSD membuat higher high saat DXY tidak mendukung weakness lanjutan. Setelah sweep high, gold membuat MSS bearish. Entry sell di FVG.

## Kesalahan Umum Pemula

- Menggunakan aset pembanding sembarangan.
- Entry hanya karena SMT.
- Membandingkan swing yang tidak setara.
- Mengabaikan chart utama.
- Memakai SMT saat news spesifik aset.

## Checklist Sebelum Entry

- Apakah pasangan aset relevan?
- Apakah divergence terjadi di liquidity penting?
- Apakah chart utama memberi sweep?
- Apakah ada MSS/displacement?
- Apakah entry di PD Array?

## Checklist Pemahaman

- Saya tahu SMT adalah konfluensi.
- Saya bisa membedakan bullish dan bearish SMT.
- Saya tahu SL dan TP tetap dari chart utama.
- Saya tahu kapan korelasi tidak layak dipakai.

## Latihan Mandiri

Ambil 20 contoh dua aset berkorelasi. Catat SMT yang berhasil dan gagal. Tulis apakah SMT muncul sebelum atau sesudah sweep.

## Ringkasan Bab

SMT membantu membaca ketidaksepakatan antar market. Gunakan sebagai penguat konteks, bukan sebagai tombol entry.

## Hubungan dengan Bab Lain

Bab berikutnya membahas Daily Bias dan Weekly Profile, yaitu konteks arah yang membuat SMT, PO3, dan entry model lebih terarah.
