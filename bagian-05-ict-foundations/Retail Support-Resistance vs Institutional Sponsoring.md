# [[Retail Support-Resistance vs Institutional Sponsoring]]

> [!info] Ikhtisar
> Banyak trader transisi (dari Retail ke SMC) masih membawa penyakit lama: mengagungkan garis horizontal yang memantulkan harga berulang kali ([[Support]]/[[Resistance]] klasik). Dalam algoritma ICT, [[Support]]/[[Resistance]] adalah ilusi. Konsep nyata yang menggerakkan harga adalah **[[Institutional Sponsoring]]** (Sponsor Institusional).

## 1. Jebakan [[Support]] & [[Resistance]] Ritel

Buku teks ritel mengajarkan: *"Semakin sering sebuah level harga disentuh ([[Support]]) dan memantul, semakin kuat level tersebut."* (Contoh: Pola Double Bottom atau Triple Bottom).

[[IPDA]]/Algoritma merancang jebakan terbaliknya: **Semakin sering sebuah level disentuh, semakin lemah level tersebut!**
*   Setiap pantulan di [[Support]] ritel memancing lebih banyak *Buyer* untuk masuk.
*   Setiap *Buyer* yang masuk akan meletakkan *Stop Loss* (Sell Stop) tepat di bawah garis tersebut.
*   Hasilnya: Garis [[Support]] tersebut berubah menjadi bom waktu likuiditas ( [[Engineered Liquidity]] ). Algoritma hanya menunggu waktu yang tepat untuk menembusnya (*Stop Hunt*).

## 2. Kekuatan Sejati: [[Institutional Sponsoring]]

Jika institusi (*Smart Money*) benar-benar ingin menggerakkan harga ke atas secara permanen, mereka **tidak akan** membiarkan harga menyentuh harga rata-rata mereka berulang kali (karena itu akan memberi kesempatan ritel untuk ikut menumpang).

Sebagai gantinya, institusi menggunakan konsep **Sponsoring**:
1.  Harga membentuk Bullish [[Order Block]] (OB) pertama dan terbang.
2.  Saat harga kembali turun (koreksi), ia tidak dibiarkan jatuh ke OB pertama. Sebaliknya, algoritma menciptakan Bullish OB KEDUA di harga yang lebih tinggi (Premium) dan menggunakannya sebagai pijakan.
3.  Proses ini berlanjut: OB bertumpuk di atas OB yang lebih tinggi (*Order Flow* yang sehat).

Dalam *[[Institutional Sponsoring]]*, setiap penembusan resistensi minor langsung disusul oleh penciptaan *[[Fair Value Gap]]* (FVG) dan OB baru yang saling melindungi punggung satu sama lain. Algoritma menolak memberikan harga diskon yang dalam.

## 3. Cara Membaca Pertarungan (Tape Reading)

Cara terbaik membedakan S&R Ritel vs Sponsoring adalah dengan membaca pertarungan antar [[Order Block]] berlawanan:

*   **S&R Ritel:** Harga memantul dari bawah, lalu memantul dari atas, menciptakan zona *sideways* tanpa ada blok yang jelas yang dihancurkan (*Chop*).
*   **[[Institutional Sponsoring]]:** Harga naik menabrak sebuah *Bearish [[Order Block]]* yang kuat. Alih-alih memantul turun, satu buah *candle* Bullish berukuran raksasa (*Displacement*) menelan mentah-mentah Bearish OB tersebut dan langsung menutup di atasnya. Bekas Bearish OB yang hancur itu langsung berubah fungsi menjadi pijakan baru ( [[Breaker Blocks dan Mitigation Blocks|Breaker Block]] ). Ini adalah konfirmasi 100% bahwa tren naik sedang disponsori penuh oleh algoritma.

> [!TIP]
> Saat Anda berada dalam tren naik yang didukung oleh Sponsoring, jangan pernah menggunakan *[[Order Block]]* terendah (dasar) sebagai target *Buy Limit*. Gunakan *[[Fair Value Gap]]* atau *[[Order Block]]* tertinggi yang baru saja terbentuk, karena algoritma yang agresif tidak akan mengizinkan harga kembali ke dasar.
