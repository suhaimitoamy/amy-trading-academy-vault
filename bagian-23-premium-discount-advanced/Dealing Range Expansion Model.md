# [[Dealing Range]] Expansion Model
> [!info] Ikhtisar
> **[[Dealing Range]] Expansion Model** menjelaskan bagaimana harga berekspansi dari area konsolidasi, menciptakan rentang perdagangan (*[[Dealing Range|dealing range]]*) yang baru, dan bagaimana algoritma akan mengkalibrasi ulang rentang tersebut ke dalam zona [[Premium dan Discount]].

## Apa itu [[Dealing Range]]?
*[[Dealing Range]]* ditentukan oleh *Swing High* (puncak) dan *Swing Low* (dasar) terbaru di mana likuiditas berada. Ketika harga menembus (*expand*) keluar dari salah satu sisi, ia mulai membentuk rentang yang baru.

## Mengapa Ekspansi Ini Penting?
Algoritma [[IPDA]] (*Interbank [[Price Delivery]] Algorithm*) selalu bekerja dalam rentang (*range*). Setelah ekspansi terjadi dan sebuah rentang baru terbentuk, algoritma akan selalu mencari harga yang "adil" (*fair value*), yakni Ekuilibrium (50%).
Harga di atas 50% = Premium (Mahal, ideal untuk Jual).
Harga di bawah 50% = Discount (Murah, ideal untuk Beli).

## Kapan & Bagaimana Mengidentifikasinya?
1. Cari pergerakan impulsif yang memecah struktur (*Expansion*).
2. Temukan dasar dorongan (*Swing Low*) dan ujung ekstrim dari dorongan (*Swing High*).
3. Tarik Fibonacci dari *Low* ke *High* tersebut untuk mendefinisikan *[[Dealing Range]]*.
4. Tunggu *Retracement* kembali ke dalam zona optimal (Premium untuk *Sell*, Discount untuk *Buy*).

## Kriteria Trading
- **Entry**: Menunggu harga *pullback* melewati 50% rentang menuju [[PD Array]] yang berlokasi di area ekstrim (misal: FVG atau [[Order Block]] di level diskon 62% - 79%).
- **Invalidasi (SL)**: Struktur *swing* utama di ujung rentang tertembus oleh *body candle*.
- **Target (DOL)**: Menuju sisi luar dari *[[Dealing Range]]* (likuiditas di *Swing High/Low* yang baru terbentuk).

> [!info] Ikhtisar
> > [!tip] Pesan Mentor
> > Jangan pernah mengejar harga yang sedang lari (ekspansi). Biarkan dia membentuk *[[Dealing Range]]*, temukan garis tengahnya, lalu bersabarlah menunggu harga kembali padamu dengan harga diskon atau premium yang pantas.
