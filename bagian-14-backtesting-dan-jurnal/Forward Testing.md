[Beranda](../index.html) › [Bagian 14 — Backtesting dan Jurnal](index.html)

Bagian 14 — Backtesting dan Jurnal

# [[Forward Testing]]

![[chart_default_8ea57360.svg]]


Jika *Backtesting* adalah simulasi penerbangan di ruang kelas, maka **[[Forward Testing]]** adalah menerbangkan pesawat sungguhan di kondisi cuaca nyata, meskipun masih menggunakan simulator (akun demo) atau pesawat ringan (lot sangat kecil). Banyak trader merasa strategi mereka sudah sempurna saat backtesting, namun hancur berantakan saat dibawa ke dunia nyata. Mengapa? Karena ada satu variabel besar yang tidak ada di backtesting: **Waktu Tunggu (Patience)**.

Saat backtesting manual, kamu bisa mempercepat waktu (fast forward) jika pasar sedang sepi. Kamu tidak merasakan kebosanan menunggu harga bergerak selama 4 jam. Namun di *live market*, satu candle H4 benar-benar butuh 4 jam untuk terbentuk! Di sinilah [[Forward Testing]] mengambil peran krusial.

## Apa Itu [[Forward Testing]]?

![[chart_default_826f903a.svg]]


[[Forward Testing]] adalah proses menguji strategi trading kamu di kondisi pasar saat ini (real-time). Kamu melihat chart yang sedang berjalan (live data), menunggu setup muncul sesuai aturanmu, dan mencatat hasilnya. [[Forward Testing]] biasanya dilakukan di Akun Demo (Demo Account) atau di Akun Live namun dengan risiko paling minimal (Micro Lot / 0.01 lot).

**Aturan Emas:** Jangan pernah mempertaruhkan uang dalam jumlah besar pada strategi yang belum melewati tahap [[Forward Testing]] minimal 1-2 bulan.

## Perbedaan Mencolok Backtesting vs [[Forward Testing]]

![[chart_default_2dc4bd13.svg]]


Kenapa hasil backtesting seringkali jauh lebih bagus daripada [[Forward Testing]]? Ini adalah fenomena umum. Berikut alasannya:

* **Sisi Emosional (Psikologi):** Saat backtesting, kamu tidak takut untuk klik "Buy" setelah kalah 3 kali karena kamu tahu tidak ada uang sungguhan yang hilang. Saat [[Forward Testing]] (terutama jika menggunakan uang kecil), tekanan emosional mulai muncul. Kamu mulai ragu, tanganmu gemetar untuk klik "Buy", atau kamu menutup posisi terlalu cepat karena takut harga berbalik.
* **FOMO dan Kebosanan:** [[Forward Testing]] menguji kesabaranmu. Saat tidak ada setup, kamu dipaksa untuk *"sit on your hands"* (tidak melakukan apa-apa). Banyak pemula akhirnya memaksakan *entry* karena bosan.
* **Slippage dan Spread:** Di backtesting (terutama TradingView), harga selalu tereksekusi dengan sempurna di garis yang kamu tarik. Di *live market*, ada yang namanya *Spread* (selisih harga jual/beli) dan *Slippage* (loncatan harga saat berita besar). [[Forward Testing]] akan menunjukkan apakah strategimu bisa bertahan menghadapi biaya transaksi nyata ini.

## Langkah-langkah Melakukan [[Forward Testing]]

![[chart_default_246d4c53.svg]]


Bagaimana cara [[Forward Testing]] yang benar agar datanya seakurat backtesting?

### 1. Gunakan Akun Demo atau Cent/Micro Account

Banyak profesional menyarankan menggunakan akun *Micro/Cent* dengan modal kecil (misal $10-$50) daripada akun Demo. Kenapa? Karena kehilangan $1 sungguhan memberikan efek psikologis yang lebih nyata daripada kehilangan $10,000 uang monopoli di akun Demo. Namun jika kamu benar-benar belum punya dana, akun Demo jauh lebih baik daripada nekat langsung menggunakan modal besar.

### 2. Tetapkan Jadwal Trading yang Realistis

Saat backtesting, kamu mungkin menguji Sesi Asia, London, dan New York sekaligus. Di dunia nyata, kamu tidak bisa begadang 24 jam. Tentukan jam kerjamu. Misalnya, kamu hanya akan [[Forward Testing]] dari jam 19.00 - 22.00 WIB (Sesi New York). Jika ada setup bagus di luar jam itu, abaikan. Ini melatih kedisiplinan hidupmu.

### 3. Catat di Jurnal yang Sama

Gunakan *template spreadsheet* yang sudah kamu buat dari bab sebelumnya. Catat setiap setup yang kamu ambil secara *real-time*. Jangan menunda pencatatan hingga akhir minggu, karena kamu akan lupa apa yang kamu rasakan saat mengeksekusi *trade* tersebut.

## Berapa Lama Harus [[Forward Testing]]?

![[chart_default_a13167e2.svg]]


Tidak ada angka pasti, namun patokan yang wajar adalah **minimal 20 hingga 50 kali trade**, atau sekitar **1 hingga 2 bulan**. Jika dalam 1 bulan kamu mengambil 30 trade secara real-time dan hasilnya masih konsisten (meskipun profitnya tidak sebesar saat backtesting), maka strategimu siap dinaikkan "pangkatnya" ke akun Live sesungguhnya.

## Kesimpulan

![[chart_default_3d0ccf58.svg]]


[[Forward Testing]] adalah filter terakhir sebelum kamu terjun ke medan perang sesungguhnya. Proses ini akan menelanjangi semua kelemahanmu: apakah kamu kurang sabar, apakah kamu sering balas dendam, atau apakah kamu sering mengubah aturan di tengah jalan. Jangan buru-buru. *Market* tidak akan lari kemana-mana. Persiapkan senjatamu dengan matang melalui [[Forward Testing]].

Materi ini dirangkum dan disusun ulang dari bahan Materi Trading Amy ZIP serta batch PDF ICT/SMC/XAUUSD yang sudah dikirim.

[← Template Backtesting](../bagian-14-backtesting-dan-jurnal/04-template-backtesting.html)[Daftar Materi](../daftar-materi.html)[Demo Sebelum Live →](../bagian-14-backtesting-dan-jurnal/06-demo-sebelum-live.html)