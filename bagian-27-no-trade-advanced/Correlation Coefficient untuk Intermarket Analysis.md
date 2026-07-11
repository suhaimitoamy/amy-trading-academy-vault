# [[Correlation Coefficient untuk Intermarket Analysis]]

> [!info] Ikhtisar
> Anda sudah mengetahui pentingnya DXY dan US10Y untuk *Gold* (Analisis Intermarket). Namun, mengandalkan mata telanjang untuk melihat arah pergerakan sering kali menipu. Di sinilah **Correlation Coefficient (CC)** digunakan. Ini adalah alat matematis untuk mengukur "seberapa patuh" Gold terhadap DXY pada hari tersebut.

## 1. Apa itu Correlation Coefficient (CC)?

Dalam *TradingView*, CC adalah indikator yang memberikan nilai dari **-1 hingga +1**.
*   **+1 (Positif Sempurna):** Kedua instrumen bergerak persis ke arah yang sama.
*   **0 (Nol):** Tidak ada hubungan sama sekali, bergerak acak.
*   **-1 (Negatif Sempurna):** Kedua instrumen bergerak seperti cermin sempurna (satu naik, satu turun).

Secara alamiah (historis), hubungan **XAUUSD vs DXY** dan **XAUUSD vs US10Y** seharusnya berada di angka **-0.8 hingga -1.0** (Korelasi Negatif Kuat). Emas naik, Dolar turun, dan sebaliknya.

## 2. Cara Setting di TradingView

1.  Buka grafik **XAUUSD**.
2.  Buka tab *Indicators*, cari **Correlation Coefficient**.
3.  Pada pengaturan (*settings*) indikator tersebut, ubah simbol pembandingnya menjadi **DXY** atau **US10Y**.
4.  Batas periodenya (Length) gunakan standar **20** (untuk representasi 1 bulan perdagangan).

## 3. Kapan Harus Bertrading dan Kapan Harus Berhenti (The Filter)

Indikator CC ini **Bukan** alat eksekusi Buy/Sell, melainkan filter "Lampu Merah/Lampu Hijau" untuk modal Anda.

*   **Lampu Hijau (Normal Condition):** Jika garis CC berada jauh di bawah nol (misal **-0.8 atau -0.9**), ini berarti Dolar dan Emas sedang sinkron menari bersama. Ini adalah kondisi di mana pola-pola SMC (OB, FVG, *Sweep*) akan bekerja dengan akurasi 90%. Anda aman untuk bertrading.
*   **Lampu Merah (Warning/Divergence):** TIBA-TIBA, Anda melihat garis CC naik mendekati angka **0** (misal -0.2), atau bahkan menyeberang menjadi **Positif (+0.3)**. Ini berarti terjadi anomali makro (Emas naik, dan DXY juga ikut naik secara bersamaan).
    *   **Apa artinya?** Algoritma [[IPDA]] sedang dimanipulasi oleh intervensi non-standar (misalnya Bank Sentral sedang panik memborong dolar dan emas bersamaan karena krisis, atau ada institusi raksasa yang melakukan *hedging* tertutup).
    *   **Tindakan Anda:** Jangan sentuh XAUUSD! Dalam kondisi CC yang rusak (mendekati 0 atau positif), semua *[[Order Block]]* dan FVG Anda akan ditembus algoritma tanpa ampun. Algoritma teknikal telah dimatikan sementara oleh *Order Flow* panik.

> [!CAUTION]
> Mengetahui KAPAN harus tidak bertrading sama pentingnya dengan mengetahui KAPAN harus *entry*. Menggunakan *Correlation Coefficient* akan menyelamatkan Anda dari berhari-hari *Stop Out* beruntun saat pasar XAUUSD sedang diputus korelasinya oleh penguasa dunia.
