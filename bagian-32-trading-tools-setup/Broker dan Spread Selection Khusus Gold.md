# [[Broker dan Spread Selection Khusus Gold]]

> [!info] Ikhtisar
> XAUUSD adalah salah satu instrumen dengan volatilitas dan likuiditas tertinggi di dunia. Namun, karena ini adalah komoditas logam mulia (bukan pasangan uang murni), biaya transaksinya jauh lebih rumit. Memilih broker yang salah untuk bertrading *Gold* dengan metode ICT (terutama saat menggunakan [[OTE]] 1-Menit) adalah bunuh diri finansial.

## 1. Masalah Spread di Gold

Spread normal untuk EURUSD pada broker yang bagus adalah 0.0 hingga 0.2 pips.
Namun untuk XAUUSD, batas spread sangat bervariasi:
*   **Broker Retail A-Book (ECN Asli):** Spread XAUUSD biasanya berkisar antara 10 hingga 20 sen (1 hingga 2 pips standar).
*   **Broker B-Book (Bandar/Market Maker):** Spread bisa dikunci tetap di 30-40 sen (3-4 pips), atau disembunyikan dalam bentuk komisi raksasa.

**Mengapa ini fatal bagi ICT?**
Jika Anda mencari *entry* M1 (1-Menit) menggunakan *Inversion FVG* dengan *Stop Loss* hanya 15 pips (1.5 dolar di Gold), *spread* sebesar 3 pips sudah memakan **20% dari jarak Stop Loss Anda**. Ini berarti Anda akan sering terkena *Stop Out* palsu meskipun harga tidak pernah menyentuh level SL Anda secara grafik.

## 2. Kriteria Broker Gold Berkualitas

Jangan pernah mendaftar di broker hanya karena mereka memberikan "Bonus Deposit 100%". Pialang yang baik tidak butuh bonus semacam itu. Cari broker dengan spesifikasi mutlak berikut:

1.  **Tipe Akun RAW / ECN:** Anda harus membuka tipe akun RAW (spread nyaris nol), meskipun Anda harus membayar komisi tetap per Lot (misal $7 per 1 Lot standar). Hitungan matematika membuktikan bahwa membayar komisi JAUH lebih murah daripada menanggung pelebaran spread di XAUUSD.
2.  **Server Eksekusi:** Lokasi *server* fisik broker sangat memengaruhi latensi (*ping*). Jika Anda berada di Asia Tenggara, carilah broker yang memiliki *server* ekuinoks di Singapura atau Tokyo, BUKAN di Siprus. Eksekusi yang telat 500 milidetik saat NFP akan menghancurkan posisi *Market Execution* Anda.
3.  **Rekam Jejak Slippage:** (Lihat materi [[Spread Widening dan Slippage Gold Saat News]]). Uji broker Anda menggunakan akun Demo (atau *real* lot mikro) saat berita rilis. Jika SL Anda ditarik sejauh 50 pips di bawah harga yang dipasang, segera tarik dana Anda dan tinggalkan broker tersebut.

## 3. Contract Size (Ukuran Lot Standar)

Hati-hati dengan perbedaan spesifikasi kontrak XAUUSD antar broker!
*   Di **Broker A**, 1 Lot Standar XAUUSD = 100 Ounce (Jika harga bergerak $1, Anda untung/rugi $100). Ini adalah standar industri.
*   Di **Broker B** (terutama broker mikro/sen), 1 Lot XAUUSD mungkin disamakan dengan 1 Ounce atau 10 Ounce saja.

Selalu klik kanan pada *symbol* XAUUSD di Metatrader Anda, pilih **Specification**, dan cek *Contract Size*. Jika Anda salah menghitung ini, [[Position Sizing Saat Volatilitas Tinggi (NFP-FOMC)|Manajemen Risiko]] Anda akan hancur berantakan di hari pertama bertrading.
