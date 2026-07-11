# [[Market Maker Buy Model (MMBM) vs Market Maker Sell Model (MMSM)]]

> [!info] Ikhtisar
> Anda sudah menguasai konsep payung besarnya: [[Market Maker X Model (MMXM)]]. Namun, arsitektur pembalikan harga (reversal) memiliki dinamika spesifik yang berbeda antara model pembelian (MMBM) dan model penjualan (MMSM). Modul ini membedah anatomi khusus keduanya.

## 1. Market Maker Buy Model (MMBM)

**Skenario Inti:** Algoritma bertujuan untuk mendistribusikan harga ke area Premium untuk mengambil *Buy Stops* historis, namun sebelum itu ia harus mengakumulasi pesanan Beli (*Buy*) di harga *Deep Discount* dengan cara menipu ritel agar mereka menjual (*Sell*).

*   **Fase 1: Original Consolidation (Di Atas):** Harga bergerak *sideways* di masa lalu (sebelah kiri grafik). Ini akan menjadi target akhir ([[Draw on Liquidity]]) dari keseluruhan siklus.
*   **Fase 2: Smart Money Distribution (The Drop):** Harga mulai anjlok ke bawah secara bertahap, membentuk resistensi miring (*Trendline*) atau serangkaian Lower Highs. Trader ritel melihat ini sebagai Tren Turun yang kuat (Downtrend) dan mulai agresif melakukan *Sell*.
*   **Fase 3: Smart Money Accumulation (The Turn):** Harga masuk ke *Point of Interest* (POI) Timeframe Besar di zona diskon yang dalam (misal: Bullish OB H4). Terjadilah **[[Smart Money Reversal (SMR)]]**. [[IPDA]] mulai memborong semua pesanan Sell ritel tersebut.
*   **Fase 4: Low [[Resistance]] [[Liquidity Run]] (The Buy Side):** Begitu mesin berbalik arah, harga akan meroket naik menembus setiap resistensi minor yang dibentuk di Fase 2 dengan sangat mulus (LRLR). Mengapa mulus? Karena institusi sudah menghisap seluruh energi *seller* di bawah.

## 2. Market Maker Sell Model (MMSM)

**Skenario Inti:** Kebalikan dari MMBM. Algoritma [[IPDA]] ingin menjatuhkan harga ke dasar (Diskon Dalam), tetapi ia harus membujuk ritel untuk masuk *Buy* secara agresif di pucuk (Premium) agar Smart Money bisa *Sell* besar-besaran (Distribusi).

*   **Fase 1: Original Consolidation (Di Bawah):** Konsolidasi di masa lalu yang menjadi target likuiditas (*Sell Stops*) di akhir siklus.
*   **Fase 2: Smart Money Accumulation (The Climb):** Harga merangkak naik dengan cantik. Ritel disuguhkan pola *Higher Highs* dan *Higher Lows* yang menggoda, mendorong mereka menekan *Buy*. 
*   **Fase 3: Smart Money Distribution (The Turn):** Harga menyentuh Premium Array tingkat makro (Misal: Bearish [[Rejection Block]] Harian). Terjadi **[[Smart Money Reversal (SMR)]]**. Algoritma seketika menumpahkan miliaran dolar pesanan Jual (*Sell*), mengisi *Limit Sell* mereka dari *Buy Stops* (SL) para trader ritel yang baru saja terjebak FOMO di ujung reli tren.
*   **Fase 4: The Sell Side Drop:** Sama seperti model *Buy*, pergerakan kembali ke arah *Original Consolidation* akan terasa sangat cepat, panik, dan mudah (LRLR ke bawah).

## 3. Kunci Mengeksekusi MMBM/MMSM

Rahasia terbesar untuk tidak tersesat di tengah kedua model ini adalah: **Memecah Grafik Menjadi Dua (Garis Simetris).**

1.  Tarik garis vertikal tepat di titik SMR (titik pembalikan absolut di ujung bawah untuk MMBM, atau ujung atas untuk MMSM).
2.  Setiap *[[Order Block]]* atau FVG yang berada di **sebelah kiri** garis tersebut (masa lalu) **TIDAK BOLEH** digunakan sebagai tempat *Entry*. Blok-blok masa lalu itu HANYALAH target *Take Profit* ([[Draw on Liquidity]]).
3.  Anda **HANYA** boleh menaruh posisi *Entry* (*Buy/Sell Limit*) pada FVG atau *[[Order Block]]* baru yang tercipta di **sebelah kanan** garis vertikal tersebut (di fase pengiriman harga yang sedang aktif).

> [!WARNING]
> Miskonsepsi mematikan: Jangan mencoba menebak di mana [[Smart Money Reversal (SMR)]] akan terjadi saat Fase 2 sedang berlangsung kencang. Biarkan SMR benar-benar terjadi, biarkan struktur pertama hancur (MSS), dan berpartisipasilah pada Fase 4 (Jalan Tol LRLR) yang jauh lebih aman.
