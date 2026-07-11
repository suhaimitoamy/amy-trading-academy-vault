# [[RTH vs ETH (Waktu Trading Klasik)]]

> [!info] Ikhtisar
> Dalam kalender waktu operasi bursa dunia, algoritma [[IPDA]] (Interbank [[Price Delivery]] Algorithm) memisahkan pengiriman harganya berdasarkan jam aktif. Dua zona besar ini dikenal dengan **Regular Trading Hours (RTH)** dan **Electronic Trading Hours (ETH)**. Membedakan kapan harus memakai grafik RTH atau ETH adalah pondasi utama terutama jika Anda bertrading Instrumen Indeks (US30, SPX, NAS100) maupun emas (XAUUSD).

## 1. Electronic Trading Hours (ETH)

*   **Definisi:** Ini adalah waktu perdagangan elektronik secara keseluruhan di seluruh dunia (24/5), di luar jam bursa fisik New York.
*   **Waktu Open:** Pukul **18:00 EST (Jam 6 Sore Waktu New York)**. Inilah yang di dalam konsep ICT disebut sebagai **True Day Open** (Pembukaan Hari Sejati).
*   **Fungsi:** ETH menampung sesi Asia (*Asian Range*) dan Sesi London. Harga pembukaan pada pukul 18:00 EST (garis *True Day Open*) digunakan algoritma sebagai fondasi harga absolut harian. Harga di bawah 18:00 EST adalah Discount murni, harga di atasnya adalah Premium murni.

## 2. Regular Trading Hours (RTH)

*   **Definisi:** Ini adalah jam operasi fisik bursa saham Amerika Serikat (Wall Street). Di jam inilah volume terbesar (dari institusi dan reksa dana) membanjiri pasar.
*   **Waktu Open:** Pukul **09:30 AM EST (Pagi Waktu New York)**.
*   **Waktu Close:** Pukul **16:00 PM EST (Sore Waktu New York)**.
*   **Fungsi:** Pada 09:30 AM EST, algoritma secara brutal menginjeksikan likuiditas baru yang sering kali menciptakan pergerakan sangat kejam yang kita sebut **[[Judas Swing]] New York**. Titik *Open* RTH (09:30) menjadi batas filter sekunder algoritma selain ETH.

## 3. Kegunaan Memisahkan RTH dan ETH

Khusus untuk *trader* instrumen berisiko tinggi seperti Index dan Gold, Anda bisa menyaring grafik Anda di *TradingView* menjadi versi **RTH saja (Hanya 09:30 AM - 16:00 PM)** (tanpa menampilkan *candlestick* sesi Asia dan London).

Mengapa ini dilakukan?
*   **Gap Harga (Opening Gap):** Saat Anda melihat *chart* khusus RTH, Anda akan sering melihat *Gap* (lompatan kosong) dari harga penutupan RTH kemarin (16:00 PM) ke harga pembukaan RTH hari ini (09:30 AM). Celah (*Gap*) inilah yang sebenarnya merupakan *Imbalance* raksasa yang diukur oleh ICT melalui [[NDOG]] (New Day Opening Gap).
*   Jika Anda membiarkan grafik dalam mode standar (ETH penuh), *Gap* tersebut tidak akan terlihat secara visual, karena sudah tertutup secara alami oleh pergerakan *candlestick* semalaman (Asia & London). Namun, bagi algoritma, *Gap* tersebut masih "terbuka" dan belum diseimbangkan dengan pesanan pada jam reguler institusi (RTH).

## Ringkasan Eksekusi

*   Gunakan garis pembukaan **ETH (18:00 EST / True Day Open)** untuk menentukan apakah harga saat ini secara teknikal mahal (*Premium*) atau murah (*Discount*) untuk bias **satu hari penuh**.
*   Gunakan garis pembukaan **RTH (09:30 AM EST)** sebagai penanda volatilitas dan injeksi *Smart Money* baru. Cari FVG atau OB yang ditembus tepat setelah jam ini, karena itu adalah arah sebenarnya yang ingin dicapai institusi Wall Street.
