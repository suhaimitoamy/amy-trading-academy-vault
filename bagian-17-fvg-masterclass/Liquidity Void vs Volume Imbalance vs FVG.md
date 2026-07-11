# [[Liquidity Void vs Volume Imbalance vs FVG]]

> [!info] Ikhtisar
> Ketiga *[[PD Array]]* ini mendeskripsikan kondisi ketidakseimbangan harga, namun ketiganya berbeda secara anatomi. Trader sering menyamaratakan ketiganya sebagai "Gap", padahal algoritma [[IPDA]] merespons masing-masing dengan kecepatan (Velocity) yang sangat berbeda.

## 1. [[Fair Value Gap]] (FVG)
*   **Anatomi:** Terdiri dari 3 *candle*. Terjadi kekosongan *body* harga di antara ekor (*wick*) *candle* pertama dan ekor *candle* ketiga.
*   **Sifat Algoritma:** Ini adalah area **Entry Point** (Zona Diskon/Premium). Algoritma menggunakan FVG sebagai titik pijakan untuk melontarkan harga kembali ke arah tren.
*   **Respons Harga:** Harga biasanya akan bereaksi seketika saat menyentuh FVG, terutama jika menyentuh titik *Consequent Encroachment* (50%).

## 2. Volume Imbalance (VI)
*   **Anatomi:** Terjadi BUKAN di antara tiga *candle*, melainkan tepat di perbatasan dua *candle* yang bersebelahan. *Body* (harga Open/Close) dari kedua *candle* tersebut **tidak saling bersentuhan**, meninggalkan sebuah celah kosong. NAMUN, ekor (*wick*) dari kedua *candle* tersebut saling tumpang tindih melewati celah kosong tadi.
*   **Sifat Algoritma:** VI menunjukkan bahwa pesanan telah dieksekusi (oleh *wick*), tetapi institusi menolak untuk menahan harga (Close) di level tersebut. Ini adalah tanda kelemahan likuiditas tingkat tinggi.
*   **Respons Harga:** VI adalah magnet yang JAUH lebih kuat dari FVG. Jika harga mendekati VI, ia sering kali akan "terhisap" ke tengah-tengah VI tersebut sebelum memantul, tidak sekadar menyentuh pinggirannya seperti FVG.

## 3. Liquidity Void (LV)
*   **Anatomi:** Sehamparan pergerakan harga satu arah (satu warna *candle*, misal hijau semua) yang sangat panjang, bisa terdiri dari 4, 5, atau lebih *candle* *Displacement* berjejer tanpa ada *candle* warna berlawanan sama sekali.
*   **Sifat Algoritma:** Ini adalah area di mana pengiriman harga ([[Price Delivery]]) terjadi terlalu cepat (biasanya saat berita NFP/FOMC) sehingga tidak ada perdagangan dua arah yang sehat.
*   **Respons Harga:** Berbeda dengan FVG (sebagai pijakan masuk), LV berfungsi sebagai **[[Draw on Liquidity]] (Target Akhir)**. [[IPDA]] akan secara bertahap merangkak lambat (Retracement) untuk mengisi kehampaan *Void* ini secara perlahan.

> [!CAUTION] Perbedaan Eksekusi
> *   **FVG:** Letakkan *Limit Order* untuk ikut tren.
> *   **Volume Imbalance:** Letakkan *Limit Order* TEPAT di tengah celah VI, bukan di pinggirannya.
> *   **Liquidity Void:** JANGAN masuk *trade* di dalam *Void*. Gunakan *Void* HANYA sebagai target Take Profit Anda dari posisi yang dibuka sebelumnya.
