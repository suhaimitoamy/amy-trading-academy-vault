# [[BISI (Buyside Imbalance) dan SIBI (Sellside Inefficiency)]]

> [!info] Ikhtisar
> *[[Fair Value Gap]]* (FVG) hanyalah istilah "marketing" yang populer di kalangan ritel agar mudah diucapkan. Dalam terminologi [[IPDA]] (Interbank [[Price Delivery]] Algorithm) yang asli dari Michael J. Huddleston, celah harga tidak disebut FVG. Mereka disebut dengan nama ilmiahnya yang mendeskripsikan persis apa yang rusak di dalam *Order Flow*: **BISI** dan **SIBI**.

## 1. BISI (Buyside Imbalance Sellside Inefficiency)
Sering disebut oleh komunitas sebagai "Bullish FVG" atau FVG Hijau.

*   **Kepanjangan:** *Buyside Imbalance* (Ketidakseimbangan pada sisi Beli) dan *Sellside Inefficiency* (Ketidakefisienan pada sisi Jual).
*   **Anatomi [[IPDA]]:** Pada *candle Displacement* yang panjang, algoritma menumpahkan miliaran dolar pesanan Beli (*Buyside*) secara ekstrem dan terburu-buru. Karena dilakukan terlalu cepat, pihak Penjual (*Sellside*) tidak memiliki cukup waktu atau kesempatan yang efisien (*Inefficiency*) untuk mencocokkan (*match*) penawaran di level-level harga tersebut.
*   **Akibatnya:** Meninggalkan celah kosong tiga-lilin (*three-candle gap*). Harga Beli merobek grafik ke atas, tetapi tidak ada transaksi Jual yang terjadi di ruang kosong tersebut.
*   **Kewajiban Mesin:** Karena pasar perbankan menganut asas *Fair Value* (Nilai Wajar), algoritma diprogram untuk kembali (me-*retrace*) ke dalam kotak kosong (BISI) ini di masa depan untuk "menawarkan" harga yang adil kepada pihak *Seller* yang terlewatkan tadi. Saat harga kembali ke BISI, pesanan *Limit Beli* tersembunyi dari institusi siap melontarkannya kembali ke atas.

## 2. SIBI (Sellside Imbalance Buyside Inefficiency)
Sering disebut oleh komunitas sebagai "Bearish FVG" atau FVG Merah.

*   **Kepanjangan:** *Sellside Imbalance* (Ketidakseimbangan pada sisi Jual) dan *Buyside Inefficiency* (Ketidakefisienan pada sisi Beli).
*   **Anatomi [[IPDA]]:** Ini adalah jatuhnya pasar (Crash/Dump). Institusi membongkar muatan (Distribusi) barang secara agresif. Penjual menekan pasar dengan brutal, sementara Pembeli absen (tidak punya efisiensi ruang untuk masuk).
*   **Akibatnya:** Meninggalkan celah kosong ke bawah.
*   **Kewajiban Mesin:** Harga suatu saat akan "dipompa" ( *retracement* naik) kembali ke dalam SIBI ini agar pembeli bisa berpartisipasi, dan tepat di saat itulah institusi akan menumpahkan sisa pesanan Jual (*Limit Sell*) mereka untuk melanjutkan tren terjun bebas ke jurang.

## 3. Mengapa Mengetahui Nama Aslinya Penting?

Banyak *trader* ritel gagal karena menganggap FVG hanyalah sebuah "kotak sakti" yang memantulkan harga.
Dengan memahami konsep murni BISI dan SIBI, Anda mengerti **Mengapa** harga berbalik.

*   Anda tidak sedang menembak "*[[Support]]/[[Resistance]]*" tak kasat mata.
*   Anda sedang menembak tempat kejadian perkara di mana rantai algoritma perbankan (*Tape Reading*) mengalami putus koneksi sementara waktu, dan mereka WAJIB menjahit kembali ( *re-balance* ) rajutan harga yang sobek tersebut. 

> [!CAUTION] FVG yang Kedaluwarsa
> Jangan berharap harga memantul di sebuah BISI jika tren skala besar (Macro Narrative) sedang sangat kencang ke bawah. Di saat seperti itu, [[IPDA]] tidak peduli pada "penyeimbangan wajar", mereka hanya peduli pada **Kehancuran Likuiditas**. SIBI/BISI HANYA BISA ditransaksikan jika beresonansi kuat dengan target ([[Draw on Liquidity]]) *Timeframe* besar.
