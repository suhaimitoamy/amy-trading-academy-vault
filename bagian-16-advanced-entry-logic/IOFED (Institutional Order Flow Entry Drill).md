# [[IOFED (Institutional Order Flow Entry Drill)]]

> [!info] Ikhtisar
> Banyak trader ICT merasa frustrasi saat tren sedang berjalan sangat kuat (seperti NFP Day), harga terus meluncur, tetapi **tidak pernah membentuk [[Fair Value Gap]] (FVG) sama sekali**. Harga merayap perlahan tanpa celah. Dalam kondisi likuiditas super padat ini, Anda tidak bisa menunggu FVG. Anda harus menggunakan **IOFED ([[Institutional Order Flow]] Entry Drill)**.

## 1. Apa itu IOFED?

IOFED adalah teknik masuk pasar (Entry) tingkat lanjut saat [[IPDA]] sedang berada dalam kondisi **Market Maker (High [[Resistance]] Liquidity)** yang sangat kaku, di mana harga dikirim perlahan lapis demi lapis tanpa meninggalkan lubang (Gap/FVG) sedikitpun.

*   Dalam kondisi normal, Anda menunggu harga menembus level, membuat FVG, lalu Anda *Buy* di FVG tersebut.
*   Dalam kondisi IOFED, **setiap ekor candle (Wick) yang menembus badan candle sebelumnya bertindak sebagai FVG Mini**.

## 2. Mekanika "The Staircase" (Tangga Order Flow)

Bayangkan sebuah tren naik (*Uptrend*) yang sangat rapi di *Timeframe* M1 atau M5:
1.  Candle 1 (Hijau) ditutup.
2.  Candle 2 (Hijau) terbuka, turun sedikit (membuat ekor bawah), masuk ke dalam rentang *badan* Candle 1, lalu melesat naik dan ditutup.
3.  Candle 3 (Hijau) terbuka, turun sedikit, menabrak puncak badan Candle 2, lalu melesat naik.
4.  **TIDAK ADA FVG.** Semuanya rapat.

**Cara Eksekusi IOFED:**
*   Anda tidak perlu mencari FVG. *[[Order Block]]* dalam kondisi ini bergeser terus setiap menit.
*   Begitu sebuah *candle* ditutup (Misal Candle 3), Anda meletakkan **Buy Limit** TEPAT di titik Pembukaan (*Open Price*) Candle 3 tersebut, atau di titik *High* dari Candle 2.
*   Tujuannya adalah menangkap pergerakan "Ekor" ( *Wick* ) dari Candle 4 yang akan turun sebentar sepersekian detik untuk memitigasi harga sebelum melanjutkan tren hijau.

## 3. Kapan Harus Menggunakan IOFED?

Teknik IOFED **SANGAT BERBAHAYA** jika digunakan di pasar yang sedang *sideways* (Konsolidasi). Anda akan dibantai.

IOFED **HANYA BOLEH** digunakan dalam 2 kondisi:
1.  **Macro Expansion:** Anda tahu secara absolut (berdasarkan *Daily Bias* dan *News Calendar*) bahwa hari ini [[IPDA]] akan berlari menuju target likuiditas sejauh 100 pips.
2.  **LRLR (Low [[Resistance]] [[Liquidity Run]]):** Jalur di depan sangat bersih tanpa halangan (*Clean Traffic*). Saat [[IPDA]] berlari kencang tanpa hambatan, ia tidak punya waktu untuk membuat *retrace* dalam membentuk FVG.

> [!CAUTION] Penempatan Stop Loss di IOFED
> Karena Anda menembak di *timeframe* mikro tanpa struktur pelindung (seperti FVG atau OB tebal), *Stop Loss* Anda harus sangat mekanikal. Tempatkan SL tepat di bawah titik terendah ( *Low* ) dari 2 *candle* sebelum *candle* *entry* Anda. Jika SL ini tersentuh, itu berarti IOFED gagal dan mesin [[IPDA]] sedang melakukan *reversal* atau membuat FVG besar. Keluar segera.
