# Bab 1 — Dari Backtesting ke Demo dan Live Kecil

## Peran Bab Ini dalam Alur Buku

Bab ini adalah jembatan setelah backtesting. Sampai titik ini, pembaca sudah belajar membaca chart, menyusun rule, mencatat jurnal, dan menguji setup di data historis.

Sekarang pertanyaannya berubah: bagaimana membawa sistem itu ke kondisi market berjalan tanpa langsung merusak akun?

## Posisi Bab dalam Buku

Bab ini berada di **Bagian 11: Roadmap Live Trading dan Pengembangan Sistem**. Sebelum bab ini, pembaca datang dari bagian case study dan backtesting. Setelah bab ini, alur bergerak ke pengembangan sistem dan maintenance edge.

## Bahasa Awam Sebelum Istilah Teknis

Istilah di bagian ini lebih operasional daripada teknikal:

- `backtesting`: menguji rule pada data historis.
- `demo trading`: melatih eksekusi pada market berjalan tanpa risiko uang riil.
- `live kecil`: trading dengan uang riil ukuran sangat kecil untuk menguji emosi dan disiplin.
- `drawdown`: penurunan akun dari puncak modal akibat rangkaian loss.
- `expectancy`: rata-rata harapan hasil sistem dalam jangka panjang.

## 1. Kenapa Backtesting Belum Cukup

Backtesting memberi data, tetapi tidak memberi tekanan psikologis yang sama seperti market berjalan.

Saat backtesting, Anda bisa berhenti kapan saja. Anda bisa mempercepat candle. Anda juga tahu bahwa semua data sudah terjadi.

Saat demo atau live kecil, market bergerak perlahan. Anda harus menunggu. Anda bisa merasa bosan, takut, FOMO, atau ingin membalas loss.

Karena itu, backtesting adalah tahap penting, tetapi bukan tahap akhir.

## 2. Urutan Transisi yang Sehat

Gunakan urutan berikut:

1. **Backtest rule**
   Kumpulkan minimal 50-100 contoh setup dengan rule yang sama.

2. **Forward test di demo**
   Jalankan rule pada market berjalan tanpa uang riil.

3. **Evaluasi kepatuhan**
   Ukur bukan hanya profit/loss, tetapi apakah entry, Stop Loss, Take Profit, dan exit mengikuti rule.

4. **Live kecil**
   Jika demo sudah stabil, gunakan ukuran risiko sangat kecil.

5. **Scale bertahap**
   Ukuran risiko hanya boleh naik setelah data dan disiplin membuktikan kesiapan.

## 3. Syarat Sebelum Live Kecil

Jangan masuk live kecil hanya karena merasa paham teori.

Minimal, Anda harus punya:

- rule tertulis;
- data backtesting;
- jurnal demo;
- batas risiko per trade;
- batas loss harian dan mingguan;
- daftar kondisi kapan tidak trade;
- bukti bahwa Anda bisa menerima loss tanpa revenge trading.

Kalau salah satu belum ada, tetap di demo.

## 4. Ukuran Risiko Saat Live Kecil

Live kecil bukan tempat mengejar profit. Tujuannya menguji perilaku Anda saat uang riil terlibat.

Gunakan risiko yang sangat kecil, misalnya:

- 0.25% per trade;
- 0.5% per trade;
- atau ukuran nominal yang tidak mengganggu psikologi.

Jika risiko kecil saja membuat Anda panik, sistem belum siap dinaikkan.

## 5. Kesalahan Umum yang Perlu Dihindari

- Menganggap hasil backtest pendek sudah cukup.
- Langsung menaikkan lot setelah beberapa win.
- Mengubah rule setelah satu atau dua loss.
- Membandingkan hasil sendiri dengan trader lain.
- Melupakan jurnal karena merasa sudah live.

## Latihan Praktis

Buat dokumen kecil berisi:

- nama setup utama;
- syarat validasi;
- trigger entry;
- posisi Stop Loss;
- target Take Profit;
- risiko per trade;
- kondisi tidak trade;
- target jumlah trade demo sebelum live kecil.

Dokumen ini menjadi kontrak kerja Anda sendiri.

## Kesimpulan Bab

Backtesting membuktikan bahwa rule punya potensi. Demo membuktikan bahwa Anda bisa menjalankan rule pada market berjalan. Live kecil membuktikan bahwa psikologi Anda tetap stabil saat uang riil terlibat.
