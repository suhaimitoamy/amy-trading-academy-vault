# Market Maker X Model (MMXM)

> [!info] Ikhtisar
> **MMXM** terdiri dari Market Maker Buy Model (MMBM) dan Market Maker Sell Model (MMSM). Ini adalah cetak biru sejati tentang bagaimana algoritma ([[IPDA]]) merekayasa harga. Pasar bergerak dari konsolidasi awal, manipulasi, hingga akhirnya membalikkan arah untuk kembali ke konsolidasi awal tadi (Original Consolidation).

## Apa itu MMXM?
Ini adalah siklus pengiriman harga lengkap yang menggambarkan bagaimana Smart Money membangun posisi. Model ini berbentuk kurva atau parabola dan dibagi menjadi dua sisi: **Buy Side of the Curve (BSoC)** dan **Sell Side of the Curve (SSoC)**.

Untuk **MMSM (Sell Model)**:
1. **Original Consolidation:** Harga berada di kisaran (range) akumulasi awal.
2. **Buy Side of the Curve:** Harga perlahan naik, menciptakan serangkaian higher highs, mengundang retail untuk membeli. Sering ditandai dengan Reaccumulation.
3. **[[Smart Money Reversal (SMR)]]:** Harga mencapai POI HTF (Premium [[PD Array]]) dan berbalik arah. Sering disertai [[SMT Divergence]].
4. **Sell Side of the Curve:** Harga mulai turun secara agresif. FVG dan [[Order Block]] ditembus (menjadi Inversion).
5. **[[Draw on Liquidity]] (Target Utama):** Harga kembali ke Original Consolidation dan mengambil likuiditas di bawahnya.

## Mengapa MMXM Sangat Kuat?
Karena ia menceritakan narasi yang lengkap. Retail trader sering terjebak membeli di puncak SSoC, padahal Smart Money sedang membongkar posisi beli mereka (distribusi) untuk mulai menjual. Dengan memahami MMXM, kita tidak menebak arah, melainkan menyelaraskan diri di fase yang tepat.

## Kapan & Bagaimana Mengidentifikasinya?
Cari Original Consolidation di timeframe H1 atau M15. Saat harga bergerak menjauh dan mendekati Key Level HTF, bersiaplah mencari **Smart Money Reversal**. 

> [!tip] Low Risk Entry
> Jangan pernah mencoba menebak SMR. Tunggu hingga SMR terbentuk, lalu cari **Low Risk Sell (LRS)** di kaki pertama SSoC, setelah [[Market Structure Shift]] (MSS) terjadi.

## Kriteria Eksekusi (Contoh MMSM)
- **Entry:** Masuk pada **Low Risk Sell** (FVG/OB pertama yang terbentuk setelah SMR) atau pada fase Redistribusi di Sell Side of the Curve.
- **Invalidasi (SL):** Di atas SMR High atau di atas struktur redistribusi terakhir.
- **Target (DOL):** Secara bertahap, targetkan level likuiditas di BSoC, namun target pamungkasnya selalu berada di **Original Consolidation**.
