# Bab 2 — Iterasi Edge dan Maintenance Sistem

## Peran Bab Ini dalam Alur Buku

Bab ini menutup perjalanan buku dengan satu prinsip penting: sistem trading bukan benda mati. Sistem perlu dijaga, diuji ulang, dan diperbaiki dengan data.

Perbaikan sistem harus dilakukan dengan disiplin. Jika setiap loss membuat rule diganti, trader tidak sedang melakukan iterasi; ia sedang bereaksi emosional.

## Posisi Bab dalam Buku

Bab ini berada di **Bagian 11: Roadmap Live Trading dan Pengembangan Sistem**. Sebelum bab ini, pembaca sudah mempelajari transisi dari backtesting ke demo dan live kecil. Setelah bab ini, proses belajar kembali berputar ke jurnal, backtesting, dan review berkala.

## Bahasa Awam Sebelum Istilah Teknis

Istilah penting di bab ini:

- `edge`: keunggulan statistik yang membuat sistem layak dijalankan dalam jangka panjang.
- `sample size`: jumlah data trade yang cukup untuk menilai sistem.
- `over-optimization`: mengubah rule terlalu detail agar cocok dengan data masa lalu, tetapi lemah di market nyata.
- `maintenance`: proses merawat rule, jurnal, dan evaluasi sistem.
- `playbook`: kumpulan contoh setup terbaik dan terburuk yang menjadi referensi pribadi.

## 1. Edge Tidak Dinilai dari Satu Trade

Satu trade tidak membuktikan apa-apa.

Satu win tidak berarti sistem hebat. Satu loss tidak berarti sistem rusak.

Edge baru bisa dinilai dari kumpulan data yang cukup besar. Karena itu, trader harus berpikir dalam seri, bukan dalam satu hasil.

Pertanyaan yang lebih sehat:

- Bagaimana hasil 50 trade terakhir?
- Setup mana yang paling stabil?
- Session mana yang paling buruk?
- Apakah loss terjadi karena sistem atau pelanggaran rule?
- Apakah expectancy masih positif?

## 2. Kapan Sistem Boleh Diubah

Sistem boleh diubah jika ada data yang cukup.

Contoh alasan objektif:

- satu setup konsisten rugi setelah 50-100 sampel;
- session tertentu menurunkan performa secara jelas;
- target terlalu jauh dan sering gagal tercapai;
- Stop Loss terlalu ketat dan sering terkena noise;
- rule entry terlalu longgar sehingga banyak false trigger.

Sistem tidak boleh diubah hanya karena:

- baru mengalami dua loss;
- melihat strategi orang lain;
- bosan menunggu setup;
- ingin win rate lebih tinggi tanpa melihat expectancy.

## 3. Cara Melakukan Iterasi yang Sehat

Gunakan proses berikut:

1. Temukan masalah dari jurnal.
2. Buat hipotesis kecil.
3. Uji ulang di data historis.
4. Forward test di demo.
5. Terapkan live kecil jika hasilnya membaik.

Jangan mengubah lima hal sekaligus. Jika terlalu banyak variabel diubah, Anda tidak tahu mana yang benar-benar memperbaiki sistem.

## 4. Bangun Playbook Pribadi

Playbook adalah kumpulan contoh nyata.

Isi playbook:

- setup terbaik;
- setup yang gagal tetapi sesuai rule;
- setup yang harus dihindari;
- contoh FOMO;
- contoh exit emosional;
- contoh trade yang ditahan dengan baik;
- contoh kondisi market yang tidak cocok untuk sistem.

Playbook membuat pembelajaran lebih visual dan personal.

## 5. Kesalahan Umum yang Perlu Dihindari

- Mengubah sistem setiap minggu.
- Menambah indikator tanpa alasan data.
- Menghapus rule hanya karena tidak sabar.
- Terlalu fokus pada win rate, lupa expectancy.
- Tidak memisahkan kesalahan analisis dan kesalahan disiplin.

## Latihan Praktis

Ambil 20 trade terakhir dari jurnal Anda.

Beri label:

- sesuai rule atau tidak;
- win, loss, atau BE;
- alasan entry;
- alasan exit;
- kesalahan utama jika ada;
- satu perbaikan kecil untuk batch berikutnya.

Jangan ubah sistem sebelum label ini selesai.

## Kesimpulan Bab

Trader expert bukan orang yang tidak pernah salah. Trader expert adalah orang yang punya proses untuk menemukan kesalahan, mengujinya dengan data, memperbaikinya secara kecil, lalu mengulang proses itu tanpa merusak disiplin.
