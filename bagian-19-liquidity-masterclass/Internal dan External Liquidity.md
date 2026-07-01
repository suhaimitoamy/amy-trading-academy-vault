[Beranda](../index.html) › [Bagian 19 — Liquidity Masterclass](index.html)

Bagian 19 — Liquidity Masterclass

# [[Internal dan External Liquidity]]

![[chart_liquidity_0803a0eb.svg]]


Selamat datang di materi **[[Internal dan External Liquidity]]**. Pembahasan ini adalah bagian paling krusial dari eksekusi tingkat lanjut dalam **Liquidity Masterclass**. Setelah Anda memahami apa itu likuiditas, bagaimana fungsinya sebagai target dan *trigger*, serta bagaimana membedakan *Sweep* dan *Run*, sekarang saatnya kita menyatukan semua kepingan \*puzzle\* tersebut. Kita akan mempelajari bagaimana algoritma (*Smart Money*) memindahkan harga dari satu titik ke titik lain secara sistematis menggunakan konsep Likuiditas Internal dan Eksternal.

Bayangkan pergerakan pasar layaknya ritme pernapasan manusia. Anda menarik napas (mengumpulkan energi ke dalam), lalu menghembuskan napas (mengeluarkan energi keluar). Atau bayangkan sebuah karet gelang yang direntangkan ke luar batasnya, lalu dilepaskan sehingga terpental kembali ke titik tengahnya. Seperti itulah algoritma pengiriman harga (*Interbank [[Price Delivery]] Algorithm* / IPDA) bekerja. Pasar secara abadi bergerak bolak-balik antara *External Range Liquidity* (ERL) dan *Internal Range Liquidity* (IRL).

## Apa itu External Range Liquidity (ERL)?

![[chart_consolidation_653c408c.svg]]


**External Range Liquidity** adalah likuiditas yang mengendap dengan manis di **luar** rentang pergerakan harga saat ini. Secara spesifik, ERL terletak tepat di atas titik tertinggi (*Extreme Highs*) dan tepat di bawah titik terendah (*Extreme Lows*) dari sebuah *swing* atau \*range\* yang sedang kita amati.

Mengapa disebut "Eksternal"? Karena batas-batas ini mendefinisikan perimeter dari pergerakan harga. Di area inilah para *retail trader* paling banyak menempatkan Stop Loss dan *Breakout Orders* mereka. Contoh paling umum dari letak ERL meliputi:

* *Previous Day High* (PDH) dan *Previous Day Low* (PDL)
* *Previous Week High/Low* atau *Previous Month High/Low*
* *Major Swing Highs* dan *Major Swing Lows* (terutama di timeframe H4 dan Daily)
* *Equal Highs* (EQH) dan *Equal Lows* (EQL)

Ketika harga bergerak menembus level-level eksternal ini, tujuannya biasanya adalah untuk melakukan *[[Liquidity Sweep]]* (mengambil bahan bakar Stop Loss) sebelum melakukan pembalikan arah (*reversal*).

## Apa itu Internal Range Liquidity (IRL)?

![[chart_consolidation_7c7f3bfd.svg]]


Sebaliknya, **Internal Range Liquidity** adalah likuiditas dan inefisiensi harga yang terletak di **dalam** rentang pergerakan harga (*inside the range*) yang terbentuk di antara dua titik *[[External Liquidity]]* tadi.

Ketika harga bergerak kencang ke satu arah untuk membentuk sebuah *range*, pergerakan impulsif tersebut sering kali meninggalkan ketidakseimbangan (*imbalance*) di pasar. Smart Money harus kembali ke area tersebut untuk menyeimbangkan pesanan mereka atau melakukan mitigasi (*mitigation*). Area-area ini bertindak sebagai magnet internal. Contoh paling umum dari IRL meliputi:

* **Fair Value Gaps (FVG) / Imbalance:** Ini adalah bentuk IRL yang paling kuat dan paling sering dicari oleh algoritma.
* **Order Blocks (OB):** Area di mana institusi menyuntikkan pesanan besar terakhir mereka sebelum pergerakan impulsif terjadi.
* *Minor/Short-term Swing Highs* dan *Lows* yang berada di dalam *range* utama.

**Catatan Amy:** Jika Anda masih bingung, gunakan analogi rumah. *[[External Liquidity]]* adalah pagar depan dan tembok belakang rumah Anda (batas luar). Sedangkan *[[Internal Liquidity]]* adalah perabotan, meja, dan sofa yang ada di dalam rumah tersebut (batas dalam).

## Siklus Abadi Pergerakan Harga (The Delivery Cycle)

![[chart_default_e5a8748c.svg]]


Ini adalah rahasia terbesar (*Holy Grail*) dari Smart Money Concepts: **Pasar HANYA bergerak dari [[External Liquidity]] ke [[Internal Liquidity]], dan dari [[Internal Liquidity]] kembali ke [[External Liquidity]].** Tidak ada pengecualian.

Mari kita urai siklus algoritma ini langkah demi langkah:

### Fase 1: Dari Eksternal ke Internal

Katakanlah harga baru saja naik dan menembus *Previous Day High* (mengambil [[External Liquidity]]). Ingat materi *[[Sweep vs Run]]*? Jika penembusan ini hanyalah sebuah *Sweep* (meninggalkan sumbu/*wick*), maka *Smart Money* baru saja mengakumulasi pesanan *Sell* (Short) secara masif dengan memakan *Buy Stop* ritel.

Setelah pesanan *Sell* mereka terisi di harga premium (luar batas), ke mana algoritma akan mengarahkan harga selanjutnya? Tentu saja ke **Internal Range Liquidity** (IRL). Harga akan turun masuk kembali ke dalam *range* untuk mencari *[[Fair Value Gap]]* (FVG) terdekat yang ada di area diskon. FVG ini menjadi target (*[[Draw on Liquidity]]*) sementara dari pergerakan turun tersebut.

### Fase 2: Dari Internal ke Eksternal

Kini harga terus turun dan akhirnya menyentuh (*tap*) ke dalam H4 FVG ([[Internal Liquidity]]) yang berada di area diskon. Area FVG ini adalah tempat *Smart Money* menyeimbangkan kembali neraca mereka dan mungkin mengakumulasi kembali pesanan Buy (Long) di harga murah.

Begitu harga menyeimbangkan IRL ini dan menunjukkan reaksi penolakan, ke mana target algoritma berikutnya? Algoritma sekarang akan mengarahkan harga keluar menuju **External Range Liquidity** (ERL) yang baru. Targetnya adalah menembus *Swing High* yang baru saja terbentuk, atau mengejar *Previous Day High* berikutnya untuk mengambil kumpulan Stop Loss baru.

**Penting:** Mengetahui di mana posisi Anda berada dalam siklus "Eksternal ke Internal" atau "Internal ke Eksternal" adalah inti dari penentuan Bias Harian (*Daily Bias*). Jika Anda tahu harga baru saja memantul dari IRL, maka Anda harus mencari posisi searah tren menuju ERL. Jangan melawan arus!

## Bagaimana Menerapkannya dalam Trading Sehari-hari?

![[chart_default_3ff634a2.svg]]


Pemahaman teoritis di atas akan sangat luar biasa jika diterapkan langsung ke dalam rencana eksekusi (*Trading Plan*) Anda. Berikut adalah \*framework\* sederhana yang bisa Anda gunakan setiap hari:

**1. Petakan Batas Lapangan Anda (Mapping the Range):**  
Buka \*chart\* Daily atau H4. Tandai titik tertinggi (High) dan terendah (Low) dari ayunan (\*swing\*) yang paling jelas saat ini. Ini adalah *[[External Liquidity]]* Anda. Kemudian, cari apakah ada FVG atau *[[Order Block]]* besar yang belum tersentuh di tengah-tengah \*range\* tersebut. Itu adalah *[[Internal Liquidity]]* Anda.

**2. Ajukan Pertanyaan Evaluasi:**  
Tanyakan pada \*chart\*: "Harga baru saja mengambil apa?"

* Jika harga baru saja menembus *External Low* (Sweep), maka target harga berikutnya adalah naik mencari *Internal FVG* (Premium FVG).
* Jika harga baru saja turun dan mengisi *Internal FVG* di area Diskon, maka target harga berikutnya adalah terbang menembus *External High*.

**3. Eksekusi Berdasarkan Konfirmasi:**  
Misalkan harga turun dan menyentuh H4 FVG ([[Internal Liquidity]]). Jangan langsung \*Buy limit\* membabi buta. Turunlah ke \*timeframe\* M15 atau M5. Tunggu terjadinya *Market Structure Shift* (MSS) ke atas di \*timeframe\* kecil tersebut sebagai konfirmasi bahwa algoritma memang bereaksi terhadap IRL tersebut dan siap memulai fase ekspansi menuju ERL (Target High). Masuklah di *pullback*, dan letakkan Take Profit Anda dengan aman di atas *External High*.

Sebagai penutup, berhentilah melihat pergerakan *candlestick* sebagai \*chaos\* (kekacauan) yang tidak berpola. Pasar sangat terstruktur. Ia bernapas keluar (External) dan bernapas ke dalam (Internal). Dengan mengidentifikasi siklus IRL dan ERL ini secara presisi, Anda tidak hanya memprediksi arah pasar, Anda membaca lembaran kode algoritma institusi yang sebenarnya.

Materi ini disusun berdasarkan standar eksekusi lanjutan Smart Money Concepts (SMC) & Inner Circle Trader (ICT).

[← Sweep vs Run](02-sweep-vs-run.html)
[Daftar Materi](../daftar-materi.html)
[IDM Sebelum BOS →](../bagian-20-idm-[[Inducement]]-masterclass/01-idm-sebelum-bos.html)