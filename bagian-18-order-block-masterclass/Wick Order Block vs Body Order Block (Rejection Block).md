# [[Wick Order Block vs Body Order Block (Rejection Block)]]

> [!info] Ikhtisar
> Sebuah perdebatan klasik di komunitas SMC: *"Bagaimana cara menarik kotak [[Order Block]] (OB)? Dari ujung ekor (Wick) ke ujung ekor? Atau hanya fokus pada badan (Body) lilinnya saja?"* ICT memiliki aturan baku yang tidak boleh dinegosiasikan mengenai volume yang terperangkap dalam sumbu vs badan lilin.

## 1. Anatomi Body [[Order Block]] (Standard OB)

Aturan standar ICT: Kotak *[[Order Block]]* **HANYA** ditarik menutupi badan (*Body*) lilin (yaitu rentang harga *Open* hingga *Close*).

*   **Mengapa?** Karena uang institusional yang sesungguhnya ( *Bulk Volume* ) dipertukarkan di dalam badan lilin. Badan lilin merepresentasikan harga di mana pasar setuju untuk melakukan transaksi ( *Fair Value* ) selama periode tersebut.
*   **Cara Menggunakan:** Tarik garis dari titik Pembukaan ( *Open* ) hingga Penutupan ( *Close* ) dari lilin terakhir yang berlawanan arah sebelum *Displacement*. Ini adalah zona *[[Order Block]]* tingkat pertama Anda.

## 2. Wick [[Order Block]] ([[Rejection Block]] / Sumbu Penolakan)

Bagaimana dengan sumbu (*Wick/Tail*) yang sangat panjang? Sumbu bukanlah *[[Order Block]]* standar. Sumbu panjang ke atas atau ke bawah adalah entitas spesifik yang disebut **[[Rejection Block]] (Blok Penolakan)**.

*   **Anatomi [[IPDA]]:** Sumbu panjang tercipta ketika algoritma [[IPDA]] melakukan sapuan kilat (*Stop Hunt/Liquidity Raid*) ke zona Premium/Diskon dalam yang ekstrem, lalu harga langsung ditarik mundur (*Rejection*). Ekor panjang itu adalah **Gurun Pasir Likuiditas**. 
*   **Reaksi Institusi:** [[IPDA]] tahu bahwa di dalam ekor panjang itu tidak banyak transaksi jual-beli wajar yang terjadi ( *Low Volume Node* ). Oleh karena itu, di masa depan, algoritma **SANGAT SUKA** kembali ke dalam ekor panjang ini untuk "mengisinya" ( *Wick Fill* ) secara perlahan.
*   **Cara Menggunakan ([[Rejection Block]]):** Tarik kotak khusus dari ujung *Body* lilin hingga ke Ujung *Wick* lilin tersebut. Area tengah (50% / *Consequent Encroachment*) dari sumbu panjang ini adalah tempat eksekusi (*Entry*) yang sangat mematikan.

## 3. Kombinasi Eksekusi A+ (Kapan Menggunakan Body vs Wick)

1.  **Jika Lilin OB memiliki Sumbu yang Pendek:** Tarik saja kotak *[[Order Block]]* Anda di atas badan ( *Body* ) lilin tersebut. Abaikan sumbunya. Ini adalah Standar OB.
2.  **Jika Lilin OB memiliki Sumbu yang SANGAT Panjang (Pinochio Bar):** **JANGAN** menggunakan badannya sebagai tempat *Entry*. [[IPDA]] 100% akan menembus badan tersebut untuk mengambil sisa likuiditas di dalam sumbunya.
    *   Turunkan titik masuk ( *Entry Limit* ) Anda ke pertengahan (50%) dari Sumbu Panjang tersebut.
    *   Jika *[[Rejection Block]]* ini bertepatan dengan sebuah *[[Fair Value Gap]]* (FVG), maka Anda baru saja menemukan titik balik absolut (*Absolute Turnaround Point*) dari pasar.

> [!CAUTION] Penempatan Stop Loss (SL)
> Tidak peduli apakah Anda masuk (Entry) berdasarkan *Body* atau *Wick*, penempatan *Stop Loss* **SELALU** harus diletakkan TEPAT 1 atau 2 pips (atau 10-20 *ticks* di Emas) di LUAR ujung sumbu (*Wick*) absolut dari *[[Order Block]]* tersebut. Jangan pernah memotong SL Anda di dalam badan lilin. [[IPDA]] akan mencari ujung ekor tersebut.
