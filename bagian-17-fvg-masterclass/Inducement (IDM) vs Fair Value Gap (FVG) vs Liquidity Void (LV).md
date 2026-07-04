# [[Inducement (IDM) vs Fair Value Gap (FVG) vs Liquidity Void (LV)]]

> [!info] Ikhtisar
> Banyak trader kebingungan membedakan tiga istilah ini karena ketiganya sama-sama merujuk pada "ruang kosong" atau ketidakseimbangan pergerakan harga di *chart*. Namun, algoritma IPDA memperlakukan ketiganya dengan tujuan yang sangat berbeda: FVG adalah target *entry*, LV adalah target *Delivery*, dan IDM adalah jebakan.

## 1. Fair Value Gap (FVG) - Titik Keseimbangan Murni

*   **Definisi:** FVG adalah ketidakseimbangan harga (*Imbalance*) tiga-lilin (*3-candle*) di mana terdapat celah (*gap*) antara ujung *wick* Lilin ke-1 dan ujung *wick* Lilin ke-3.
*   **Fungsi Algoritma:** FVG adalah sebuah "kerusakan kecil" di pasar di mana satu pihak (pembeli/penjual) tidak mendapatkan kesempatan bertransaksi. Algoritma **WAJIB** kembali ke area ini untuk menawarkan harga yang adil (*Fair Value*).
*   **Peran Trading:** FVG adalah tempat favorit para *trader* ICT untuk meletakkan **Entry (Limit Order)**. Terutama jika FVG tersebut terletak berhimpitan dengan sebuah *Order Block* di dalam zona diskon/premium.

## 2. Liquidity Void (LV) - Kehampaan Ekstrem

*   **Definisi:** Jika FVG hanya berupa 1 celah dari 3 lilin, maka *Liquidity Void* adalah serangkaian *candle* panjang (bisa 5, 10, atau lebih) yang semuanya bergerak satu arah secara brutal tanpa ada perlawanan sama sekali. Ini menciptakan "kevakuman" likuiditas.
*   **Fungsi Algoritma:** Terjadi akibat berita besar (NFP/FOMC) atau sentimen *panic selling*. Karena *void* ini terlampau besar, algoritma biasanya tidak akan langsung menutupnya dalam satu waktu.
*   **Peran Trading:** *Liquidity Void* sangat jarang digunakan untuk *entry*. Sebaliknya, LV digunakan sebagai **Target (Draw on Liquidity)**. Harga pada akhirnya akan ditarik seperti magnet melintasi hamparan *Void* tersebut untuk mengisinya kembali secara perlahan (*Repricing*).

## 3. Inducement (IDM) - Jebakan Visual

*   **Definisi:** *Inducement* adalah segala bentuk ketidakseimbangan (termasuk FVG atau area konsolidasi kecil) yang posisinya **TIDAK LOGIS** atau terlalu prematur untuk dimasuki.
*   **Contoh Klasik:**
    Harga turun agresif dan membentuk dua buah FVG. FVG pertama ada di atas (di area *Premium* dekat *Order Block* utama). FVG kedua ada di bawah (masih di area *Discount*).
*   **Fungsi Algoritma:** FVG bawah tersebut sengaja diciptakan algoritma sebagai **Inducement (Pancingan)**. Trader tidak sabar akan *Sell* di FVG bawah tersebut. Segera setelah mereka *Sell*, algoritma akan menghancurkan FVG bawah tersebut, memakan *Stop Loss* mereka, lalu menuju ke FVG atas (Premium) untuk melakukan *Sell* institusional yang sesungguhnya.
*   **Peran Trading:** Anda HINDARI *Inducement*. Biarkan ia ditembus (*Swept*). Setelah IDM dihancurkan, barulah Anda masuk di level *Extreme* (Area POI sesungguhnya) yang ada di atasnya/bawahnya.

> [!WARNING]
> Aturan praktis untuk menghindari IDM:
> Jangan pernah mengambil *Fair Value Gap* (FVG) pertama yang terbentuk tepat setelah terjadinya *Break of Structure* (MSS), KECUALI harga sudah mengambil likuiditas dari area lain. FVG pertama sebelum harga mencapai area Diskon/Premium ideal hampir selalu merupakan *Inducement*.
