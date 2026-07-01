[Beranda](../index.html) › [Bagian 11 — Advanced ICT](index.html)

Bagian 11 — Advanced ICT

# STDV: Manipulation → Distribution

![[chart_default_84ef1b46.svg]]


Di bab sebelumnya kita menggunakan kotak Akumulasi untuk menebak kapan Manipulasi akan berhenti. Nah, setelah manipulasi itu berhenti dan **[[Smart Money Reversal (SMR)]]** terkonfirmasi, pertanyaan besar berikutnya adalah: *"Tren aslinya (Distribusi) ini akan melaju sampai harga berapa?"*

Di sinilah kita menggunakan kaki manipulasi (Manipulation Leg) itu sendiri sebagai alat ukur untuk memproyeksikan target Take Profit (TP).

## Menjadikan Tipuan Sebagai Pengukur Jarak

![[chart_default_95308802.svg]]


Dalam algoritma ICT, besaran energi yang dikeluarkan untuk memanipulasi pasar biasanya berbanding lurus dengan besaran energi yang akan dilepaskan saat tren aslinya berjalan. Singkatnya, jarak manipulasi adalah "cetakan" untuk jarak distribusi.

### Langkah-Langkah Mengukur Distribusi:

1. **Tunggu SMR Terkonfirmasi:** Pastikan manipulasi sudah benar-benar selesai, ditandai dengan adanya *Market Structure Shift (MSS)* ke arah yang berlawanan.
2. **Tandai Kaki Manipulasi ([[Judas Swing]]):** Cari titik awal di mana harga mulai bermanuver palsu (misalnya: harga pembukaan sesi London), sampai ke titik ujung (ujung jarum/wick) tempat harga berbalik. Inilah satu *leg* (kaki) manipulasi.
3. **Tarik Fibo STDV:** Tarik alat ukur dari awal manipulasi ke ujung manipulasi.
   * Jika manipulasi **turun** (menjebak *seller*, lalu berbalik naik): Tarik fibo dari **High ke Low** kaki manipulasi tersebut.
   * Jika manipulasi **naik** (menjebak *buyer*, lalu berbalik turun): Tarik fibo dari **Low ke High** kaki manipulasi tersebut.
4. **Lihat Proyeksi Searah Tren:** Angka -1, -2, -2.5, dan -4 sekarang akan membentang di arah tren yang baru (Distribusi). Ini adalah level-level di mana algoritma kemungkinan besar akan mengambil keuntungan (menghentikan distribusi).

## Menentukan Target Take Profit (TP)

![[chart_default_34e950e6.svg]]


Level mana yang harus dipilih sebagai TP? Jangan hanya memilih angka secara acak. Gunakan panduan konfluensi berikut:

* **Level -2 hingga -2.5 STDV:** Ini adalah area penyelesaian distribusi yang paling standar (Normal Day Delivery). Sangat disarankan untuk mengambil sebagian besar (atau seluruh) profitmu di area ini.
* **Konfluensi dengan Likuiditas:** Perhatikan apakah level -2 atau -2.5 STDV tersebut sejajar dengan *Previous Day High/Low* atau area *Equal Highs/Lows*. Jika sejajar, akurasi target tersebut mendekati 90%. Algoritma sangat suka mengakhiri siklus hariannya tepat di area likuiditas yang bertepatan dengan hitungan STDV.
* **Level -4 STDV:** Hanya gunakan level ini sebagai target jika market sedang dalam kondisi *High Probability Trending* (misalnya: didukung oleh berita merah yang sangat besar, atau tren mingguan yang sangat kuat). Pada hari biasa, sangat jarang harga bisa mencapai ekstensi sejauh ini tanpa melakukan *pullback* besar.

**Ringkasan Siklus AMD & STDV:**  
1. Kotak Akumulasi digunakan untuk memproyeksikan kapan Manipulasi berakhir.  
2. Kaki Manipulasi digunakan untuk memproyeksikan seberapa jauh Distribusi akan berjalan.

Dengan menguasai dua cara pengukuran STDV ini, kamu tidak perlu lagi menebak-nebak (*guessing*) di mana harus entry dan di mana harus exit. Semua sudah memiliki panduan matematisnya.

Materi ini dirangkum dan disusun ulang dari bahan Materi Trading Amy ZIP serta batch PDF ICT/SMC/XAUUSD yang sudah dikirim.

[← STDV Accumulation → Manipulation](../bagian-11-advanced-ict/07-stdv-accumulation-manipulation.html)[Daftar Materi](../daftar-materi.html)[SMT Divergence →](../bagian-11-advanced-ict/09-smt-divergence.html)