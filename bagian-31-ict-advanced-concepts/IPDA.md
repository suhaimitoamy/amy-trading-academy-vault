# IPDA (Interbank [[Price Delivery]] Algorithm)

> [!info] Ikhtisar
> **IPDA (Interbank [[Price Delivery]] Algorithm)** adalah otak di balik pergerakan harga. Menurut ICT, pasar tidak bergerak karena tekanan beli dan jual (buying/selling pressure) dari ritel, melainkan dikendalikan oleh algoritma kecerdasan buatan bank sentral yang sangat canggih. IPDA bertugas mengantarkan harga secara efisien, mencari likuiditas, dan menyeimbangkan ketidakseimbangan harga (imbalance).

## 1. Apa Itu IPDA?
IPDA adalah algoritma yang mengontrol *price action* di pasar finansial (khususnya Forex, Futures, dan Indeks). Algoritma ini berjalan berdasarkan **Waktu (Time)** dan **Harga (Price)**. Harga yang kita lihat di chart bukanlah hasil dari pertarungan *bulls vs bears*, melainkan harga sedang di-"deliver" (diantarkan) ke level-level tertentu oleh IPDA.

## 2. Mengapa Memahami IPDA Penting?
Karena jika kamu percaya harga itu acak, kamu akan selalu stres. Jika kamu paham IPDA, kamu tahu bahwa market beroperasi di bawah aturan algoritma yang sangat presisi. Tugas IPDA hanya dua:
1. **Mencari Likuiditas (Liquidity Runs):** Menembus Old High/Old Low untuk mengambil stop loss.
2. **Menyeimbangkan Harga (Rebalancing):** Mengisi [[Fair Value Gap]] (FVG) atau memitigasi [[Order Block]] yang ditinggalkan sebelumnya.

## 3. Komponen Utama IPDA
IPDA memiliki siklus atau rentang tinjauan balik (*look-back periods*) untuk menentukan signifikansi level harga yang dikenal sebagai **[[IPDA Data Ranges]]**:
- **20 hari:** Likuiditas jangka pendek.
- **40 hari:** Likuiditas jangka menengah.
- **60 hari:** Likuiditas jangka panjang.
Algoritma selalu melihat ke belakang selama 20, 40, dan 60 hari untuk menentukan ke mana arah (DOL) harga selanjutnya.

## 4. Kapan Algoritma Paling Aktif (Time)?
Algoritma tidak selalu dalam mode agresif. Ada waktu-waktu khusus yang diprogram atau dijadwalkan (disebut Killzones):
- London Open [[Killzone]] (02:00 - 05:00 AM NY time)
- New York Open [[Killzone]] (07:00 - 10:00 AM NY time)
- Waktu rilis berita ekonomi makro tinggi (lihat *[[News Driver Model]]*).

## 5. Bagaimana Identifikasi dan Implementasinya?
- **Tentukan Harga:** Temukan Premium & Discount menggunakan rentang pergerakan saat ini. IPDA memprogram harga untuk turun ke area Discount untuk Buy, dan naik ke Premium untuk Sell.
- **Tentukan Waktu:** Jangan mengambil posisi jika tidak ada jadwal "pengantaran harga" (contohnya di Dead Zone Asia atau makan siang NY).
- Selalu tanyakan: "Apakah IPDA sedang mencari Likuiditas atau sedang mengisi Inefisiensi (FVG)?"

> [!tip] Pesan Mentor
> *Time and Price*. IPDA tidak akan memberikan harga yang bagus jika waktunya tidak tepat. Harga di level [[Order Block]] yang sempurna tidak ada artinya jika dicapai di luar [[Killzone]], karena algoritma belum dihidupkan untuk merespons level tersebut. Selalu sinkronkan POI (Price) dengan [[Killzone]] (Time).
