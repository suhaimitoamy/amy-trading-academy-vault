# [[Engineered Liquidity]]

> [!info] Ikhtisar
> **Engineered Liquidity** (Likuiditas Rekayasa) adalah konsep di mana *Smart Money* secara sengaja menciptakan pola-pola pergerakan harga klasik (seperti *[[Support]]*, *[[Resistance]]*, *Trendline*, atau pola *Chart*) untuk memancing (*induce*) trader ritel agar menaruh *Stop Loss* mereka di area tertentu. Tujuannya hanya satu: menciptakan kolam likuiditas yang cukup besar untuk nantinya disapu bersih.

## 1. Mengapa Likuiditas Perlu Direkayasa?

Institusi besar (*Smart Money*) tidak bisa masuk ke pasar dengan volume miliaran dolar sembarangan. Jika mereka membeli, harus ada seseorang yang menjual dalam jumlah yang sama persis, jika tidak harga akan meloncat tanpa mereka mendapatkan pesanan penuh ( *slippage* parah).

Oleh karena itu, algoritma [[IPDA]] dirancang untuk **menciptakan ilusi keamanan**. Mereka membangun pola-pola teknikal yang terlihat sangat rapi di mata retail:
*   Sebuah *[[Support]]* yang ditahan berkali-kali.
*   *Trendline* yang memantulkan harga tiga kali berturut-turut.

Trader ritel melihat ini sebagai konfirmasi ("Wow, *[[Support]]* ini sangat kuat!"). Mereka masuk posisi beli ( *Buy*) dan menaruh *Stop Loss* (pesanan *Sell*) tepat di bawah *[[Support]]* tersebut.
Begitu pesanan *Sell* (dari SL ritel) terkumpul banyak, institusi besar dengan mudah menyapu *[[Support]]* itu ke bawah, membeli semua pesanan *Sell* ritel tersebut, lalu membalikkan harga ke arah tren yang sebenarnya.

## 2. Cara Kerja Algoritma (The Trap)

Proses rekayasa likuiditas selalu mengikuti fase berikut:
1.  **Pembangunan (*Build-Up*):** Harga bergerak bolak-balik menciptakan area *[[Support]]* atau *[[Resistance]]* yang jelas (Equal Highs / Equal Lows). Ini mengundang retail untuk bertrading pada *breakout* atau pantulan.
2.  **Penyapuan (*Sweep / Purge*):** Algoritma tiba-tiba bergerak agresif menembus area yang baru dibangun tersebut, mengeksekusi semua *Stop Loss*. Pergerakan ini sering kali sangat cepat (berupa *wick* panjang atau *Displacement* tajam).
3.  **Pembalikan (*Reversal / Delivery*):** Segera setelah kolam likuiditas (*[[Liquidity Pool]]*) diambil, harga berbalik arah dan bergerak ke target likuiditas berlawanan, sering kali tanpa memberikan kesempatan bagi retail untuk masuk kembali.

## 3. Ciri-Ciri Utama Engineered Liquidity

Bagaimana membedakan *[[Support]]/[[Resistance]]* biasa dengan likuiditas yang sedang direkayasa?
*   **Terlalu Rapi (Too Clean):** Jika sebuah *[[Support]]/[[Resistance]]* atau *Trendline* terlihat sangat sempurna di buku teks, hampir dipastikan itu adalah jebakan algoritma. Pasar jarang sekali "rapi" secara alami.
*   **Equal Highs / Equal Lows (EQH / EQL):** Dua atau lebih puncak/lembah yang berada di level harga yang hampir persis sama. Ini adalah magnet likuiditas (*Buy Stop / Sell Stop Liquidity*) nomor satu dalam ICT.
*   **Terjadi Sebelum Sesi Utama:** *Engineered Liquidity* paling sering dibangun di sesi Asia (konsolidasi pelan) agar bisa disapu pada saat London Open atau New York Open.

> [!WARNING]
> Dalam ICT, ada pepatah: *"Jika Anda tidak bisa melihat di mana letak likuiditas, maka kitalah likuiditas tersebut."* Jangan pernah mempercayai garis horizontal atau diagonal yang menahan harga berkali-kali tanpa melihat apakah ada *[[Order Block]]* atau *[[Fair Value Gap]]* di baliknya.
