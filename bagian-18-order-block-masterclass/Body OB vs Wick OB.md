[Beranda](../index.html) › [Bagian 18 — [[Order Block]] Masterclass](index.html)

Bagian 18 — [[Order Block]] Masterclass

# [[Body OB vs Wick OB]]

![[chart_order_block_898e0562.svg]]


Selamat datang kembali di **[[Order Block]] Masterclass**! Setelah kita mampu mengidentifikasi mana [[Order Block]] yang valid dan mana yang hanya jebakan (SMT), pertanyaan selanjutnya yang paling sering ditanyakan oleh trader adalah: *"Di bagian candle mana tepatnya saya harus meletakkan entry? Apakah di badan (body) candle, atau di sumbu (wick)-nya?"*.

Pertanyaan ini mungkin terdengar sederhana, namun jawabannya menentukan seberapa akurat tingkat eksekusi Anda. Mengetahui kapan harus menggunakan Body dan kapan harus menggunakan Wick akan membedakan antara Anda mendapatkan entry "sniper" (zero drawdown) dengan Anda tertinggal kereta karena harga tidak menyentuh limit order Anda. Mari kita kupas tuntas anatomi dari sebuah [[Order Block]].

## Anatomi Candle: Mengapa Body dan Wick Berbeda?

![[chart_fvg_2bab71c5.svg]]


Sebelum kita memutuskan mana yang akan digunakan, kita harus kembali ke dasar bagaimana sebuah *candlestick* menceritakan kisah pertarungan antara pembeli dan penjual.

**Body (Badan Candle)** merepresentasikan volume murni. Ini adalah kesepakatan harga di mana sebagian besar transaksi terjadi selama periode waktu tersebut. Body adalah "daging" dari pergerakan. Di situlah institusi telah mengunci pesanan mereka.

**Wick (Sumbu/Ekor Candle)** merepresentasikan penolakan harga (rejection) atau manipulasi ekstrem. Wick adalah area di mana harga bergerak cepat, mengambil likuiditas, dan langsung ditarik kembali. Dalam konsep SMC, sebuah wick panjang sering kali menyembunyikan [[Order Block]] di timeframe yang jauh lebih kecil (LTF). Misalnya, sumbu panjang di Timeframe H4, jika Anda turun (zoom-in) ke Timeframe M15, bentuknya adalah sebuah body [[Order Block]] yang utuh.

**Catatan Amy:** Sebuah prinsip ICT yang sangat kuat adalah: *"Bodies tell the story, wicks do the damage."* (Badan candle menceritakan tren utama, sumbu candle yang melakukan perusakan/pengambilan likuiditas).

## Kapan Menggunakan Body [[Order Block]]?

![[chart_order_block_092f95eb.svg]]


Secara umum, standar operasional untuk menggambar zona [[Order Block]] adalah dengan mengambil **seluruh badan candle (body) hingga ujung sumbu (wick) atas/bawahnya**. Titik entry pertama Anda biasanya diletakkan tepat di pembukaan (Open) dari badan candle OB tersebut.

Anda sebaiknya memfokuskan entry pada **Body OB** ketika menemukan kondisi berikut:

### 1. Candle [[Order Block]] Memiliki Body yang Proporsional

Jika candle terakhir sebelum pergerakan impulsif (misalnya candle bearish terakhir sebelum rally bullish) memiliki body yang cukup tebal dan sumbu yang pendek, maka konsentrasi order (pesanan) institusi berada di dalam body tersebut. Menempatkan Pending Order pada harga Open body atau ekuilibrium (50% dari body) adalah probabilitas tertinggi Anda untuk dijemput oleh harga.

### 2. Harga Berada dalam Tren Berkecepatan Tinggi (High Momentum)

Saat tren sedang bergerak sangat kuat dan agresif, pullback (koreksi harga) seringkali sangat dangkal. Harga hanya butuh menyentuh area paling atas dari body OB (untuk setup Buy) sekadar untuk mengambil sisa pesanan kecil sebelum langsung melesat kembali. Jika Anda ngotot menunggu harga masuk lebih dalam ke area wick bawah, Anda akan sering tertinggal momen.

**Penting:** Ketika Anda menggunakan Body OB untuk entry, Stop Loss (SL) **harus selalu** diletakkan beberapa pips di bawah ujung Wick terjauh dari OB tersebut, *bukan* di bawah body. Memberi ruang bernapas untuk SL sangat krusial untuk menghindari lonjakan *spread*.

## Kapan Menggunakan Wick (Sumbu) Sebagai OB Utama?

![[chart_order_block_a89df49f.svg]]


Nah, di sinilah letak rahasia dari "Sniper Entry". Ada kalanya Anda tidak boleh sembarangan entry di body candle, terutama jika anatomi candlenya terbilang ekstrem. Kita menggunakan Wick sebagai zona [[Order Block]] (biasa disebut **[[Rejection Block]]** atau **Wick OB**) dalam skenario berikut:

### 1. Candle Memiliki Sumbu yang Luar Biasa Panjang

Bayangkan Anda melihat sebuah candle pinbar dengan body yang sangat kecil tapi sumbu bawahnya memanjang ke dasar yang sangat dalam. Jika Anda menggunakan body sebagai area entry, Stop Loss Anda (yang harus ditaruh di bawah ujung wick) akan sangat lebar! Risk:Reward ratio Anda menjadi buruk. Dalam kasus ini, volume sebenarnya dari institusi tidak berada di body, melainkan tersembunyi **di dalam wick panjang tersebut**. Solusinya: Tandai 50% bagian dari sumbu panjang itu (Wick Equilibrium) dan jadikan itu sebagai zona entry Anda. Ini akan memberikan Stop Loss yang sangat ketat.

### 2. Wick Sebagai Bukti [[Liquidity Sweep]] yang Jelas

Ketika sumbu candle berfungsi secara khusus untuk menyapu likuiditas (misalnya mengambil stop loss di bawah swing low sebelumnya) dan langsung ditolak dengan cepat, sumbu itu sendiri bertindak sebagai [[Order Block]] yang independen. Market Maker sengaja menusuk harga ke area tersebut untuk mengumpulkan pesanan. Area wick ini menyimpan jutaan pending order rahasia yang belum tereksekusi seluruhnya. Saat harga kembali ke area sumbu ini di masa depan, reaksinya sering kali sangat presisi (hanya menyentuh ujung jarum lalu berbalik).

## Analogi Body dan Wick

![[chart_default_60b48bec.svg]]


Anggaplah [[Order Block]] seperti sebuah pelabuhan besar tempat kapal kargo (Smart Money) memuat barang (pesanan).

**Body OB** adalah area dermaga utama. Di sinilah aktivitas bongkar muat rutin terjadi. Jika kapal kargonya memiliki jadwal yang padat (momentum tinggi), mereka hanya akan bersandar sebentar di dermaga utama (menyentuh Body OB), mengambil barang yang sudah siap, lalu segera berangkat lagi.

**Wick OB** adalah gudang penyimpanan dalam di ujung pelabuhan. Jika ada barang khusus dalam jumlah masif yang disembunyikan di sana ([[Liquidity Sweep]] panjang), kapal kargo harus bermanuver masuk lebih dalam hingga ujung pelabuhan (menyentuh Wick) untuk mengangkut semua muatan sebelum bisa berangkat. Jika Anda tahu barang spesialnya ada di gudang dalam, untuk apa Anda menunggu di dermaga utama? Itulah gunanya menganalisa panjang wick.

## Aturan Eksekusi Praktis: "The 50% Rule" (Consequent Encroachment)

![[chart_default_faff2167.svg]]


Salah satu pedoman paling dapat diandalkan dari metode ICT terkait Body dan Wick adalah mengukur 50% dari total panjangnya (ekuilibrium).

* Jika Anda menggunakan **seluruh OB (Body + Wick)**: Tarik Fibonacci dari ujung atas ke ujung bawah candle OB. Level 50%-nya (sering disebut sebagai Mean Threshold) adalah batas maksimal harga boleh masuk. Jika sebuah body candle menembus level 50% ini dengan solid, OB tersebut dianggap sudah invalid atau akan gagal.
* Jika Anda fokus pada **Wick panjang (Sumbu)**: Tarik Fibonacci dari awal mulai wick hingga ujung akhir wick. Titik 50% dari sumbu ini disebut *Consequent Encroachment (CE)*. Area CE ini sangat ajaib dan sering menjadi titik pantulan presisi yang luar biasa.

Sebagai kesimpulan, tidak ada jawaban kaku apakah harus selalu pakai Body atau selalu pakai Wick. Konteks strukturlah yang menentukan. Trader pemula melihat candle hanya sebagai kotak merah dan hijau. Namun, setelah materi ini, Anda harus mulai melihat setiap Body sebagai volume kesepakatan, dan setiap Wick sebagai jejak penyapuan likuiditas. Fleksibilitas Anda dalam membaca "anatomi" ini akan secara dramatis meningkatkan keakuratan entry dan memperkecil rasio resiko (Stop Loss) Anda.

Setelah kita membedah OB secara mendalam, di materi berikutnya kita akan menghadapi perdebatan terpanas dalam dunia SMC: Jika dalam satu area terdapat OB dan juga FVG, mana yang lebih kuat dan mana yang harus kita pilih untuk menempatkan entry? Mari kita siapkan catatan dan lanjut ke pelajaran selanjutnya!

Materi ini disusun berdasarkan standar eksekusi lanjutan Smart Money Concepts (SMC) & Inner Circle Trader (ICT).

[← OB Valid vs OB Palsu](01-ob-valid-vs-ob-palsu.html)
[Daftar Materi](../daftar-materi.html)
[Kapan OB Lebih Kuat dari FVG →](03-kapan-ob-lebih-kuat-dari-fvg.html)