# [[IPDA]] Data Ranges (Interbank [[Price Delivery]] Algorithm)

> [!info] Ikhtisar
> Algoritma Interbank ([[IPDA]]) tidak melihat grafik tanpa akhir; ia menggunakan periode waktu "look-back" (kilas balik) spesifik untuk menentukan di mana Likuiditas dan Inefisiensi berada. Konsep **[[IPDA]] Data Ranges** adalah bagaimana kita mensinkronkan kalender kita dengan kalender algoritma.

## Apa itu [[IPDA]] Data Range?
Data Range adalah jendela waktu spesifik ke belakang yang ditinjau oleh [[IPDA]] dari hari ini (Current Day) untuk mencari level referensi [[PD Array]] ([[Order Block]], FVG, [[Liquidity Pool]]).
ICT membaginya dalam rentang hari lookback utama:
- **20 Hari (20-Day Lookback):** Digunakan untuk mencari inefisiensi harga (FVG) atau likuiditas jangka pendek.
- **40 Hari (40-Day Lookback):** Titik rujukan jangka menengah.
- **60 Hari (60-Day Lookback):** Referensi harga institusional jangka panjang yang sangat kuat (Makro).

## Mengapa Lookback Period Ini Penting?
Pasar bergerak dari masa kini menuju target di masa depan dengan berpatokan pada masa lalu. Jika harga berada di kondisi Premium pada Data Range 20 hari, tetapi algoritma melihat adanya [[Liquidity Pool]] yang belum tersentuh di dasar Data Range 60 hari, pergerakan jangka panjang mungkin akan menargetkan dasar 60 hari tersebut. 

## Kapan & Bagaimana Mengidentifikasinya?
1. Tandai hari trading saat ini.
2. Hitung mundur sejauh 20, 40, dan 60 hari perdagangan (trading days, bukan hari kalender).
3. Identifikasi **High dan Low absolut** dalam rentang waktu tersebut.
4. Temukan [[PD Array]] yang belum termitigasi dalam rentang ini (contoh: FVG harian (Daily) 20 hari lalu).

> [!tip] Matriks Premium/Discount Sejati
> Tarik Fibonacci dari Low terendah hingga High tertinggi dalam [[IPDA]] Data Range (20/40/60). Inilah area [[Premium dan Discount]] sejati yang sedang dimanipulasi oleh algo.

## Kriteria Eksekusi (Aplikasi)
- **Entry:** Jangan langsung Entry hanya berdasarkan lookback. Gunakan level dari Data Range (misal: Discount FVG dari 40-day lookback) sebagai *Higher Timeframe Point of Interest (HTF POI)* Anda.
- **Invalidasi (SL):** Bergantung pada setup lower timeframe (LTF) ketika harga merespons level Data Range tersebut.
- **Target (DOL):** Jika Anda entry dari Discount 20-hari, targetkan Equilibrium (50%) atau Premium Array dari rentang 20-hari tersebut.
