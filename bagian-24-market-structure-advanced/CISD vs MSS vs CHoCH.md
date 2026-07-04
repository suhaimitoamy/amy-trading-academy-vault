# [[CISD vs MSS vs CHoCH]]

> [!info] Ikhtisar
> Tiga istilah ini sama-sama mendeskripsikan "Perubahan Arah Struktur Harga" (Reversal), tetapi ketiganya memiliki hierarki waktu kejadian (*Timing*) dan tingkat validasi yang berbeda. Tidak memahami hierarki ini membuat *trader* sering masuk terlalu cepat (terjebak *fakeout*) atau terlalu lambat (tertinggal kereta).

## 1. CISD (Change In State of Delivery) - "Sinyal Tercepat"

*   **Definisi:** Perubahan status pengiriman harga di tingkat mikroskopis. CISD adalah titik nol dari sebuah *Reversal*.
*   **Syarat Terjadi:** Tidak membutuhkan penembusan struktur *Swing* (pucuk/lembah). CISD terjadi HANYA ketika *body candle* berlawanan menelan atau ditutup (Close) melewati *Open/Close* dari [[Order Block]] terakhir.
*   **Contoh:** Dalam tren turun, ada satu *candle* merah (Bearish OB). Jika *candle* hijau berikutnya ditutup di atas *Open* *candle* merah tersebut, CISD Bullish telah terjadi.
*   **Hierarki Waktu:** Terjadi **paling pertama** sebelum struktur *Swing* terbentuk.
*   **Tingkat Risiko:** Sangat Tinggi. Sering kali menjadi sinyal palsu jika tidak terjadi di dalam *Point of Interest (POI)* *Timeframe* Besar.

## 2. CHoCH (Change of Character) - "Peringatan Dini"

*   **Definisi:** Perubahan karakter harga. Istilah ini dipopulerkan oleh SMC modern (berakar dari teori Wyckoff) untuk menandai penembusan struktur minor pertama.
*   **Syarat Terjadi:** Harga menembus *Swing High* atau *Swing Low* terdekat (Short Term High/Low). Namun, penembusan ini bisa jadi hanya menggunakan ekor (*Wick*), tidak selalu harus *Body Close*.
*   **Hierarki Waktu:** Terjadi setelah CISD. CHoCH menandakan bahwa dorongan pembalikan arah mulai memiliki tenaga untuk mematahkan puncak kecil terdekat.
*   **Tingkat Risiko:** Sedang-Tinggi. CHoCH sangat rentan menjadi [[Liquidity Sweep]] atau sekadar *Inducement*.

## 3. MSS (Market Structure Shift) - "Konfirmasi Emas ICT"

*   **Definisi:** Kriteria mutlak ICT untuk mengonfirmasi bahwa tren telah resmi berbalik.
*   **Syarat Terjadi:** 
    1. Harus didahului oleh penyapuan likuiditas (*Stop Run / Sweep*).
    2. Menembus sebuah **[[STH, ITH, LTH (Hierarki Struktur Pasar Asli ICT)|Intermediate Term High/Low (ITH/ITL)]]**, BUKAN sekadar struktur minor.
    3. Penembusan HARUS terjadi dengan dorongan **[[Displacement (Tanda Kehadiran Smart Money)|Displacement]]** (Candle besar bertenaga penuh).
    4. Menyisakan **[[Fair Value Gap (FVG) Celah Imbalance|Fair Value Gap]]** di kaki pergerakannya.
*   **Hierarki Waktu:** Terjadi paling akhir.
*   **Tingkat Risiko:** Paling Rendah (Highest Probability). Ini adalah stempel persetujuan dari algoritma IPDA bahwa pengiriman harga (*Price Delivery*) resmi berputar arah.

> [!TIP] Aturan Eksekusi
> *   Gunakan **MSS** di Timeframe Besar (M15 / H1) sebagai penentu Bias harian Anda.
> *   Gunakan **CISD** di Timeframe Kecil (M1) SEBAGAI PELATUK (*Trigger*) *Entry* hanya jika harga sudah menyentuh FVG peninggalan MSS Timeframe Besar.
> *   Abaikan istilah CHoCH dan gunakan pakem asli ICT (CISD dan MSS) untuk menghindari kerancuan.
