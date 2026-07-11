# [[Implied Fair Value Gap]]

> [!info] Ikhtisar
> **Implied [[Fair Value Gap]] (Implied FVG)** adalah sebuah ketidakseimbangan ( *Imbalance* ) tingkat tinggi yang bersembunyi di dalam bayangan (*wick/tail*) *candle*. Secara visual, badan (*body*) dari *candle-candle* tersebut tampak saling bersentuhan tanpa ada jeda (*Gap*) fisik. Namun, algoritma [[IPDA]] membaca ruang antara ujung *wick* tersebut sebagai celah FVG sejati yang akan dihormati harganya.

## 1. Anatomi Implied FVG

Jika sebuah [[Fair Value Gap (FVG) Celah Imbalance|FVG Biasa]] dibentuk oleh 3 *candle* di mana terdapat ruang kosong di antara *wick* Candle ke-1 dan *wick* Candle ke-3, maka **Implied FVG** terlihat sedikit berbeda.

**Contoh Implied FVG Bullish (Tren Naik):**
1.  **Candle 1:** Harga naik dan mencetak puncak *wick* yang tinggi.
2.  **Candle 2:** Harga terus naik (candle besar / *Displacement*).
3.  **Candle 3:** Harga turun sedikit untuk mencetak ekor bawah (*bottom wick*).

**Kuncinya:** Pada *Implied FVG*, *body* bawah Candle ke-3 mungkin bersentuhan langsung dengan *body* atas Candle ke-1, seolah-olah pasar sudah menyeimbangkan harga (*Balanced*). Namun, jika kita mengukur dari:
*   Ujung **Wick atas Candle ke-1**, ke...
*   Bagian **Body bawah Candle ke-2 (Open/Close-nya)** (atau *Body* atas Candle ke-1, tergantung formasi spesifik wick-nya).

Inti dari *Implied FVG* adalah ketika kita melihat *wick* yang sangat panjang dari satu *candle*, disusul oleh *candle* berikutnya yang badannya (*body*) tidak menutupi *wick* tersebut sepenuhnya. Sisa *wick* yang belum tersentuh *body* itu menyimpan FVG tersembunyi yang biasa disebut sebagai **Implied [[Fair Value Gap]]**.

*(Catatan ICT: Implied FVG paling sering diukur menggunakan 50% / Consequent Encroachment (CE) dari keseluruhan rentang bayangan/wick tersebut).*

## 2. Kenapa Implied FVG Terbentuk?

*Implied FVG* adalah produk dari algoritma yang mengeksekusi pesanan dengan kecepatan sangat tinggi di *timeframe* besar, namun secara fraktal, jika Anda turun ke *timeframe* yang lebih kecil (misalnya dari H4 ke M15), Anda akan melihat bahwa *wick* yang panjang itu sebenarnya adalah sekumpulan FVG biasa yang terbuka lebar!

Algoritma menipu mata *trader* ritel yang hanya mengandalkan *body candle* untuk mencari penutupan *Gap*. Dengan meninggalkan *wick* yang tidak terisi *body*, algoritma [[IPDA]] sebenarnya meninggalkan sebuah *"beacon"* (suar) untuk kembali dikunjungi.

## 3. Cara Menggunakan Implied FVG

1.  **Gunakan Sebagai Level Sensitif (Consequent Encroachment):**
    Tarik Fibonacci Retracement dari pangkal *wick* yang menjadi area *Implied FVG* ke ujungnya. Level 50% (CE) dari rentang tersebut adalah magnet yang luar biasa presisi. Algoritma [[IPDA]] sangat sering menyentuh tepat level 50% dari *Implied FVG* ini dengan *wick* baru, lalu seketika berbalik arah.
2.  **Konfirmasi Keberlanjutan Tren:**
    Ketika harga mundur (*retracement*) dan hanya *wick* yang masuk ke zona *Implied FVG* (sementara *body* tetap ditutup di luarnya), ini adalah tanda bahwa algoritma menghormati celah tersembunyi tersebut dan sedang menyuntikkan pesanan (*Sponsoring*) untuk melanjutkan tren.

> [!WARNING]
> Jangan terobsesi mencari *Implied FVG* di setiap *wick* panjang! *Implied FVG* yang valid **hanya** memiliki probabilitas tinggi jika terjadi di dalam area **Point of Interest (POI)** yang logis, atau tepat setelah terjadinya [[Market Structure Shift]] (MSS) dengan *Displacement*.
