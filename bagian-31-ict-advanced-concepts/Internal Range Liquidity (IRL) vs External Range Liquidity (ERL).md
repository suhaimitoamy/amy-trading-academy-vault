# [[Internal Range Liquidity (IRL) vs External Range Liquidity (ERL)]]

> [!info] Ikhtisar
> Seluruh pergerakan algoritma [[IPDA]], tanpa terkecuali, adalah sebuah siklus pendulum tanpa akhir yang bergerak bolak-balik antara dua titik ekstrem: **Internal Range Liquidity (IRL)** dan **External Range Liquidity (ERL)**. Memahami pendulum ini adalah kunci untuk tidak pernah tersesat di tengah grafik yang *choppy*.

## 1. Definisi IRL dan ERL

*   **External Range Liquidity (ERL):** Ini adalah likuiditas yang berada di **LUAR** rentang harga saat ini. Bentuk fisiknya selalu berupa pucuk-pucuk dan lembah-lembah struktur (*Old Highs* / *Old Lows*). ERL berisi pesanan *Stop Loss* dari ritel.
*   **Internal Range Liquidity (IRL):** Ini adalah likuiditas yang berada di **DALAM** rentang harga (*[[Dealing Range]]*) saat ini. Bentuk fisiknya selalu berupa ketidakseimbangan ruang atau *Gap* (*[[Fair Value Gap]] / Volume Imbalance*). IRL mewakili area di mana harga belum ditawarkan secara adil kepada pembeli/penjual.

## 2. Hukum Siklus Pendulum (The Algorithm's Only Job)

Aturan pergerakan [[IPDA]] sangat kaku dan bisa diringkas dalam satu kalimat sakti:
**"Jika harga mengambil ERL, ia akan bergerak menuju IRL. Jika harga mengambil IRL, ia akan bergerak menuju ERL."**

Mari kita bedah siklusnya:
1.  **Harga menyapu Old High (Mencapai ERL).** Begitu *Buy Stops* di pucuk dimakan, algoritma telah kenyang likuiditas luar. Sekarang ia berputar arah (Reversal/Retracement) ke bawah.
2.  **Ke mana ia menuju? Menuju IRL terdekat.** Harga akan turun mencari [[Fair Value Gap]] (FVG) atau [[Order Block]] yang belum terisi di area Discount.
3.  **Harga menyentuh FVG (Mencapai IRL).** Setelah menyeimbangkan harga di IRL, algoritma memiliki energi baru (*Sponsoring*).
4.  **Ke mana ia menuju selanjutnya? Kembali memburu ERL!** Harga akan melesat kembali ke atas untuk menghancurkan *High* yang baru saja dibentuknya, mengejar *Old High* berikutnya.

Siklus ini terus berulang dari rentang waktu (*Timeframe*) bulanan hingga menit ke-1.

## 3. Aplikasi dalam Analisis Top-Down

Ini adalah rahasia terbesar *Daily Bias* ICT:
Jika Anda melihat grafik *Daily* (Harian) kemarin baru saja menyapu *High* bulan lalu (**ERL**)... Maka Anda TAHU bahwa *[[Draw on Liquidity]]* (Target magnet) untuk beberapa hari ke depan adalah **IRL** (Mencari FVG Harian di bawahnya). 

Karena target arah makronya adalah turun menuju IRL, maka di *timeframe* kecil (M15), Anda HANYA MENCARI SETUP SELL. Anda mengabaikan setiap sinyal *Buy* sampai IRL harian tersebut tersentuh. Setelah IRL harian tersentuh, bias Anda berbalik 180 derajat menjadi *Buy* untuk memburu ERL baru.
