> [!info] Ikhtisar
> Model **AMDX Mingguan (Accumulation, Manipulation, Distribution, X-Reversal)** adalah spesifikasi harian dari siklus mingguan. Ini menjabarkan "apa tugas algoritma pada setiap hari" dalam sepekan.

### Apa itu AMDX Mingguan?
Ini adalah "jadwal kerja" dari algoritma pengiriman harga ([[IPDA]]).
- **Senin = Accumulation (Akumulasi)**: Konsolidasi lambat. Membangun posisi di kedua sisi harga pembukaan mingguan.
- **Selasa = Manipulation (Manipulasi)**: Menembus ke luar dari rentang akumulasi Senin (sering disebut *[[Judas Swing]]*). Tujuannya menjemput Stop Loss trader yang terjebak di hari Senin.
- **Rabu = Distribution (Distribusi)**: Ekspansi masif. Bergerak agresif menjauhi titik manipulasi menuju ke target sesungguhnya.
- **Kamis = Distribution / Continuation**: Melanjutkan pergerakan dari hari Rabu. Sering memberikan setup *entry* paling bersih.
- **Jumat = X (Reversal / Consolidation)**: Mengambil likuiditas akhir pekan (Friday Reversal) akibat para institusi yang menutup posisi mereka, atau sekadar konsolidasi mati.

### Mengapa Model Ini Akurat?
Pasar tidak bisa tren secara lurus selama 5 hari berturut-turut. Harus ada rekayasa likuiditas (Senin/Selasa) agar bank besar bisa masuk dengan posisi raksasa (Rabu/Kamis), dan keluar (Jumat).

### Bagaimana Identifikasinya?
1. Kotak/tandai rentang pergerakan (High dan Low) dari sepanjang hari **Senin**.
2. Tunggu hari **Selasa**. Jika bias Anda *Bullish*, biarkan Selasa menembus *Low* hari Senin.
3. Setelah Selasa menunjukkan penolakan (*rejection*) yang kuat (menciptakan manipulasi), bersiaplah untuk pergerakan utama.
4. **Rabu dan Kamis** adalah hari di mana Anda akan menahan posisi (Hold) karena ini adalah fase Ekspansi murni.

---

> [!tip] Kriteria Trading
> Rabu sering kali menjadi hari paling mudah untuk ditradingkan karena arah minggu tersebut (biasanya) sudah ditetapkan oleh manipulasi hari Selasa.

- **Entry**: Bergabung dengan tren pada hari Rabu dengan mencari *[[Fair Value Gap]]* (FVG) atau sentuhan pada *[[Order Block]]* di sesi London atau New York.
- **Invalidasi (SL)**: Titik balik (*extremes*) yang diciptakan pada fase Manipulasi (Selasa). Jika level ini ditembus di hari Rabu/Kamis, AMDX model tersebut gagal.
- **Target (DOL)**: [[Draw on Liquidity]] utama pada kerangka waktu makro (Harian / Mingguan). Pada hari Jumat siang, sangat disarankan untuk mengambil sebagian besar atau seluruh *Take Profit* (TP).
