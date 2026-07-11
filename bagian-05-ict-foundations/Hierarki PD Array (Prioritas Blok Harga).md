# [[Hierarki PD Array (Prioritas Blok Harga)]]

> [!info] Ikhtisar
> Kelemahan fatal mayoritas *trader* SMC/ICT pemula adalah menganggap bahwa semua blok harga (*[[Order Block]]*, FVG, dll) memiliki kekuatan yang sama. Mereka melihat 3 [[Order Block]] berjejer dan kebingungan harus *Entry* di mana. Algoritma [[IPDA]] sangat kaku dan memiliki **Hierarki Premium & Discount Array ([[PD Array]])**. Algoritma mematuhi urutan kasta ini secara mutlak dari atas ke bawah.

## 1. Kasta Tertinggi hingga Terendah

Berikut adalah urutan kaku prioritas [[PD Array]] yang diajarkan oleh ICT. Level 1 adalah yang paling kuat dan paling pertama dicari oleh harga, level 6 adalah yang paling lemah:

1.  **Old High / Old Low ([[Liquidity Pool]] Tertinggi):** Target absolut algoritma. Menyapu puncak/lembah sebelumnya selalu menjadi prioritas di atas segalanya.
2.  **[[Rejection Block]]:** Ujung *wick* (bayangan) dari sebuah tren yang mengambil likuiditas sebelumnya. Sangat sering disentuh lalu harga langsung kabur.
3.  **[[Order Block]] (OB):** Sponsor pergerakan tren. Institusi meninggalkan jejak pesanan besar mereka di *body candle* ini.
4.  **[[Fair Value Gap]] (FVG) & Volume Imbalance:** Kekosongan harga murni akibat *Displacement*. Ini adalah blok yang paling sering terbentuk, sehingga kastanya berada di bawah [[Order Block]].
5.  **[[Breaker Block]]:** [[Order Block]] gagal yang ditembus dengan agresif, digunakan kembali untuk *entry* pembalikan.
6.  **[[Mitigation Block]]:** Blok paling lemah. Sama seperti Breaker, tapi ia gagal mengambil likuiditas (*no sweep*) sebelum ditembus. Sangat jarang digunakan kecuali di kondisi tren yang *super* kuat.

## 2. Cara Menggunakan Hierarki di Chart

Jika Anda melihat harga mundur (*retracement*) masuk ke area Discount Anda, dan di area tersebut kebetulan terdapat:
*   Sebuah FVG (Kasta 4)
*   Dan tepat di bawah FVG itu ada [[Order Block]] (Kasta 3)

**Mana yang akan dituju harga?**
Algoritma hampir dipastikan akan menembus bagian atas FVG dan masuk lebih dalam menuju [[Order Block]]. Mengapa? Karena OB menduduki kasta yang lebih tinggi (lebih berharga) di mata [[IPDA]]. [[Order Block]] mensponsori penciptaan FVG tersebut, sehingga akar masalahnya ada di OB.

> [!TIP]
> Jika Anda memiliki beberapa [[PD Array]] yang tumpang tindih, prioritaskan untuk menempatkan *Limit Order* atau eksekusi pada [[PD Array]] dengan kasta tertinggi (Angka terkecil dalam urutan di atas). 
> Jangan naif dengan langsung menaruh *Buy Limit* di FVG pertama yang Anda lihat, selalu periksa apakah ada [[Order Block]] kokoh yang menunggunya di bawah sana!
