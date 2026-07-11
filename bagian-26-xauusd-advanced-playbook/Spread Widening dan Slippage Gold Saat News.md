# [[Spread Widening dan Slippage Gold Saat News]]

> [!info] Ikhtisar
> Ini adalah rahasia kotor industri pialang (*Broker*) modern. Tidak peduli seberapa sempurna *setup* ICT Anda, jika Anda mengeksekusi posisi (atau meletakkan *Stop Loss*) tepat saat pengumuman berita besar Emas (NFP, CPI, FOMC), probabilitas Anda kehilangan uang karena manipulasi *broker* (bukan [[IPDA]]) melonjak drastis. Fenomena ini disebut **Spread Widening** dan **Slippage**.

## 1. Spread Widening (Pelebaran Selisih Harga)

*Spread* adalah selisih antara harga *Bid* (Jual) dan *Ask* (Beli). Pada kondisi normal, *spread* XAUUSD mungkin hanya berkisar antara 1 hingga 2 pips (atau 10-20 *ticks* tergantung desimal).
*   **Apa yang Terjadi Saat News?** Tepat 1 detik sebelum rilis berita CPI atau NFP, para penyedia likuiditas (*Liquidity Providers* / Bank Tier-1) secara otomatis menarik (*cancel*) seluruh *Limit Order* mereka dari buku pesanan.
*   **Hasilnya:** Pasar menjadi kosong (vakum likuiditas seketika). Broker akan melebarkan *spread* secara artifisial, bisa menjadi 20, 30, bahkan 50 pips dalam hitungan milidetik!
*   **Bahaya bagi Trader ICT:** Anda meletakkan *Stop Loss* yang sangat ketat (misal 15 pips) tepat di bawah sebuah *[[Order Block]]* untuk disiplin manajemen risiko. Saat *spread* melebar menjadi 30 pips, meskipun harga di *chart* TIDAK pernah menyentuh level Anda, posisi Anda akan langsung ditutup paksa (*Stopped Out*) oleh broker karena harga *Ask/Bid* bayangan telah mengenai batas SL Anda. Ini disebut **Spread Out**.

## 2. Slippage (Terpeleset Harga)

*Slippage* adalah kondisi di mana Anda meminta eksekusi di suatu harga (misalnya *Buy Limit* di 2300.00 atau *Stop Loss* di 2295.00), tetapi broker mengeksekusinya di harga yang jauh lebih buruk (misal SL dieksekusi di 2290.00).

*   **Mengapa Terjadi?** Saat berita rilis, *candle* bergerak puluhan pips dalam 1 milidetik (*Displacement* instan). Karena tidak ada pihak lawan yang mau menampung pesanan *Stop Loss* Anda di harga 2295.00, sistem broker akan melempar pesanan Anda terus ke bawah sampai menemukan pembeli pertama yang tersedia (di 2290.00).
*   **Kerugian Berlipat Ganda:** Anda berencana rugi hanya -1% dari modal, namun karena *slippage* parah, Anda bisa kehilangan -3% atau -5% dalam satu kali *trade*.

## 3. Strategi Perlindungan Diri (Survival Rules)

Bagi *trader* ritel modern, [[IPDA]] bukanlah satu-satunya musuh. Sistem *backend* broker juga musuh Anda. Ikuti aturan wajib ini:

1.  **Haram Menaruh Limit Order Sebelum News Besar:** Jangan pernah menggunakan *Buy Limit* atau *Sell Limit* (bahkan di FVG terbaik sedunia) 5 menit sebelum rilis NFP atau CPI. *Slippage* akan menghancurkan *entry* Anda.
2.  **Tarik Stop Loss Lebar (Jika Hold Posisi Lama):** Jika Anda sudah memiliki posisi untung (*floating profit*) yang dibuka kemarin dan ingin di-*hold* melewati masa rilis berita, pastikan SL (di titik impas / BE) diletakkan jauh dari harga saat ini.
3.  **Tunggu 3-5 Menit (Cool Down Period):** *Trade* terbaik bukanlah di saat rilis berita, melainkan **setelah** debu mereda. Tunggu *spread* kembali normal (di bawah 3 pips), biarkan algoritma [[IPDA]] selesai mengambil likuiditas ritel (Fase Protraction), lalu masuklah menggunakan model *[[Market Structure Shift]]* (MSS) di *timeframe* M1 atau M3.

> [!CAUTION] Broker "Zero Spread"
> Jangan tertipu oleh iklan broker yang menjanjikan "Zero Spread" di akun ECN/Pro mereka. Di saat NFP, semua broker tanpa terkecuali akan mengalami pelebaran *spread* yang ekstrem. Ini adalah hukum fisika kekosongan likuiditas di tingkat antarbank.
