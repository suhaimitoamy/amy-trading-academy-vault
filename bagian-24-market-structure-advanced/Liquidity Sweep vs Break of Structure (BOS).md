# [[Liquidity Sweep vs Break of Structure (BOS)]]

> [!info] Ikhtisar
> Mimpi buruk paling klasik bagi *trader* ritel dan SMC pemula adalah "Jebakan Breakout". Mereka melihat sebuah level *High* ditembus (BOS), mereka langsung *Buy*, namun harga seketika runtuh (*Fakeout*). Konsep [[IPDA]] membedakan dengan tegas antara **BOS** (Penembusan Struktur Sejati) dengan **[[Liquidity Sweep]]** (Penyapuan Likuiditas) melalui metode pembacaan *body candle*.

## 1. [[Liquidity Sweep]] (Mencari Bensin)

*   **Tujuan:** Algoritma hanya ingin memburu *Stop Loss* (*Buy Stop/Sell Stop*) yang tersembunyi di balik puncak atau lembah (*Old High/Old Low*). Ia TIDAK berniat melanjutkan harga ke arah penembusan tersebut.
*   **Karakteristik Visual (Ciri Khas):**
    *   **Wick Penetration:** Harga menembus garis struktur HANYA dengan bayangan (*wick*).
    *   **Failed Close:** Sekalipun *body candle* sempat menembus garis struktur saat ia sedang bergerak aktif, *candle* tersebut akan ditarik balik dengan kejam dan ditutup (**Close**) di BAWAH atau DI DALAM rentang garis struktur awal.
    *   **Reaksi Cepat (Whipsaw):** Segera setelah menembus (menyapu), *candle* selanjutnya akan bergerak ganas berlawanan arah.
*   **Makna Algoritmik:** Algoritma menolak menghargai level baru. Penolakan ini disebut *Rejection*, dan *wick* panjang yang terbentuk menjadi [[Hierarki PD Array (Prioritas Blok Harga)|Rejection Block]].

## 2. Break of Structure / BOS (Melanjutkan Tren)

*   **Tujuan:** Algoritma berniat mengubah *state of delivery* atau melanjutkan tren yang ada secara agresif ke tingkat harga yang baru (menuju target likuiditas eksternal / ERL yang lebih jauh).
*   **Karakteristik Visual (Ciri Khas):**
    *   **Body Close:** Syarat mutlak! *Body candle* HARUS ditutup (Close) melampaui garis puncak/lembah struktur.
    *   **Displacement:** Penembusan tidak dilakukan dengan *candle* loyo atau merayap (*Languid Break*), melainkan dengan *candle* bervolume penuh (*Displacement*).
    *   **Meninggalkan Jejak:** BOS yang valid selalu meninggalkan [[Fair Value Gap (FVG) Celah Imbalance|Fair Value Gap]] (FVG) atau memecahkan [[Order Block]] berlawanan (menjadi *Breaker*).
*   **Makna Algoritmik:** Algoritma mengizinkan pengiriman harga (*Delivery*) dan menerima valuasi harga baru di atas/bawah struktur.

## 3. Aturan Konfirmasi "The Wait" (Menunggu)

Cara teraman untuk terhindar dari *[[Liquidity Sweep]]* yang menyamar sebagai BOS adalah jangan pernah menebak apa yang sedang dilakukan *candle* yang sedang berjalan (*running candle*).

1.  **Jika harga sedang menembus level penting, angkat tangan Anda dari mouse.**
2.  Tunggu hingga bel waktu *candle* tersebut berbunyi (misal di M15, tunggu sampai penutupan menit ke-15).
3.  Lihat di mana ia ditutup (Close).
    *   Ditutup dengan Wick panjang kembali ke bawah? = **Sweep (Cari Reversal).**
    *   Ditutup solid membelah garis struktur? = **BOS/MSS (Cari Pullback ke FVG untuk Continuation).**

> [!WARNING]
> Kadang-kadang algoritma melakukan *Sweep* tingkat lanjut yang menipu: Candle pertama ditutup membelah struktur (*Body Close*), namun candle kedua SEGERA menelan balik *body* candle pertama (*Engulfing* ke bawah). Ini tetap dikategorikan sebagai *Sweep* besar, atau yang sering disebut sebagai pola **[[Turtle Soup Model A|Turtle Soup]]**. Itulah pentingnya BOS harus selalu diiringi oleh kelanjutan (*Continuation*) *Displacement*.
