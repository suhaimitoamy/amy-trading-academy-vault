# Konsep Dasar Liquidity: Bahan Bakar Market

> [!info] Ikhtisar
> > [!info] Ikhtisar
> > **Liquidity (Likuiditas)** adalah nyawa dan bahan bakar pergerakan harga. Algoritma perbankan ([[IPDA]]) tidak bergerak berdasarkan pola chart atau indikator, melainkan berburu likuiditas untuk memfasilitasi posisi pesanan institusional yang masif.

## [[Apa Itu Liquidity|Apa itu Liquidity]]?
Likuiditas pada dasarnya adalah kumpulan uang (orders). Di dalam grafik, likuiditas berbentuk:
- **Stop Loss** dari trader yang sedang dalam posisi.
- **Pending Order** (Buy Stop/Sell Stop) dari trader tipe breakout.

## Apa Bedanya dengan SnD?
- **SnD Tradisional** fokus pada *area historis* masa lalu tempat harga memantul.
- **Liquidity** fokus pada *di mana uang berada saat ini*. SnD sering kali statis, sedangkan Liquidity bersifat dinamis ([[Draw on Liquidity]]). Jika sebuah area SnD terlalu jelas, di sanalah likuiditas (uang) berkumpul.

> [!warning] Aturan Emas
> Jika kamu tidak bisa melihat di mana likuiditas berada, maka **kamu** adalah likuiditasnya.

## Internal vs [[External Liquidity]]
Penting untuk memahami perpindahan harga antar likuiditas. Algoritma selalu bergerak dari External ke Internal, dan dari Internal ke External.

### 1. External Range Liquidity (ERL)
Likuiditas yang berada di luar jangkauan (range) harga saat ini.
- **[[Buy Side Liquidity]] (BSL):** Area di atas Swing High, Previous Day High (PDH), Equal Highs. Di sini banyak *Buy Stop* (Breakout trader) dan *Buy to Cover* (SL dari trader Sell).
- **[[Sell Side Liquidity]] (SSL):** Area di bawah Swing Low, Previous Day Low (PDL), Equal Lows. Berisi *Sell Stop* dan SL dari trader Buy.

### 2. Internal Range Liquidity (IRL)
Likuiditas atau inefisiensi yang berada di dalam pergerakan naik/turun yang sedang terjadi.
- Contoh utamanya adalah **[[Fair Value Gap]] (FVG)** atau Imbalance.
- Setelah mengambil External (misal menyapu Swing High), algoritma akan menarik harga mundur menuju Internal (menutup FVG) untuk menyeimbangkan pasar.

## 🎯 Siklus Trading Likuiditas
- **Kapan / Bagaimana Identifikasi:** Market bergerak konsolidasi -> Sapu ERL (Stop Hunt) -> Masuk ke IRL (FVG) -> Ekspansi ke ERL berikutnya.
- **Entry:** Ketika harga selesai menyapu *[[External Liquidity]]* (Sweep) dan menolak (Reject) dengan kuat, atau saat kembali merespons *[[Internal Liquidity]]* (FVG).
- **Invalidasi (SL):** Di luar wick manipulasi ([[Judas Swing]]).
- **Target (DOL):** [[Liquidity Pool|Liquidity pool]] di sisi yang berlawanan (misal: jika sweep SSL, target BSL).
