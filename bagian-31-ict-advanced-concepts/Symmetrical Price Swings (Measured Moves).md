# [[Symmetrical Price Swings (Measured Moves)]]

> [!info] Ikhtisar
> **Symmetrical Price Swings** (Ayunan Harga Simetris) adalah konsep matematis dari algoritma pengiriman harga ([[IPDA]]). Dalam kondisi pasar tertentu, algoritma tidak memindahkan harga secara acak, melainkan menggunakan pengulangan ayunan ( *measured moves*) di mana jarak pergerakan dari titik A ke titik B akan direplikasi secara identik (100% simetris) menjadi pergerakan dari titik C ke titik D.

## 1. Dasar Pemikiran Algoritma

Harga sering bergerak dalam struktur **A - B - C - D**:
* **A ke B:** Ayunan impulsif (dorongan pertama).
* **B ke C:** Fase retracement/koreksi (menuju [[Optimal Trade Entry (OTE)]]).
* **C ke D:** Ayunan dorongan kedua (melanjutkan tren).

Dalam algoritma ICT, panjang ayunan **A ke B** sering kali akan *persis sama* (simetris) dengan panjang ayunan **C ke D**. Jika dorongan A ke B berjarak 50 pips, maka saat koreksi selesai di titik C, harga cenderung menempuh jarak 50 pips ke titik D sebelum algoritma mematikan dorongannya.

## 2. Kapan Simetri Ini Berlaku Sempurna?

Kesalahan terbesar trader adalah mengukur simetri di saat pasar sedang tidak stabil. Simetri algoritma bekerja paling baik pada kondisi berikut:

1. **Low Volatility Environment (Konsolidasi/Pasar Sepi):** Pada hari-hari di mana tidak ada berita High Impact (berita Merah/CPI/NFP), algoritma menggunakan pengiriman harga mekanikal (simetris) untuk perlahan mengambil target likuiditas.
2. **Targeting (Mencari Level Take Profit):** Daripada menebak-nebak di mana harga akan berhenti, Anda bisa menggunakan jarak ayunan sebelumnya untuk menentukan area Take Profit mutlak.

## 3. Cara Mengukur (Fibonacci Setup)

Anda tidak perlu menghitung pip secara manual. Gunakan alat Fibonacci Retracement dengan sedikit modifikasi:

1. Atur pengaturan Fibonacci Anda untuk menampilkan level **0, 1**, dan **-1**.
2. Tarik Fibonacci dari ujung ayunan dorongan (titik B) mundur ke awal dorongan (titik A). (Gunakan ekor ke ekor / *wick to wick*).
3. Anda akan melihat level **-1** muncul di bagian atas (untuk tren naik) atau bagian bawah (untuk tren turun).
4. Jarak dari level 0 ke level -1 adalah jarak 100% dari ayunan sebelumnya. Namun, karena titik awal ayunan kedua (titik C) mungkin berada di level 50% atau 62% [[OTE]], Anda harus memindahkan/menyesuaikan kotak ukuran (atau menggunakan alat *Trend-Based Fib Extension*) dari titik C untuk memproyeksikan jarak 100% (1.0) penuh ke target D.

> [!WARNING]
> Konsep ini berbeda dengan [[Standard Deviation Projections]]. STDV mengukur "rentang konsolidasi/manipulasi awal" yang diproyeksikan secara kelipatan (misal -2.0, -2.5). Sedangkan Symmetrical Swings mengukur "ayunan dorongan tren utuh" yang diproyeksikan 1 banding 1.
