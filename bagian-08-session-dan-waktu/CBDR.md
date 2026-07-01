> [!info] Ikhtisar
> **CBDR (Central Bank Dealers Range)** adalah rentang harga spesifik yang digunakan oleh algoritma antar-bank untuk menetapkan parameter dasar pergerakan harian yang akan datang. Rentang ini dapat digunakan untuk memproyeksikan target *High* dan *Low* harian.

### Apa itu CBDR?
CBDR adalah selisih antara titik Tertinggi (High) dan Terendah (Low) yang terjadi di dalam rentang waktu **14:00 EST (2:00 PM) hingga 20:00 EST (8:00 PM)**. Ini mencakup periode penutupan sesi New York yang sepi dan awal masuknya sesi Asia.

### Mengapa CBDR Digunakan?
Pada jendela waktu ini, volume pasar sangat rendah. Rentang yang tercipta di sini dianggap sebagai "basis ekuilibrium" harian sebelum dimulainya pergerakan besar di sesi London dan New York berikutnya. Algoritma menggunakan rentang tenang ini sebagai tolok ukur (parameter) untuk mengekspansi harga.

### Kapan Menggunakan CBDR?
Dianalisa setiap hari setelah pukul 20:00 EST, sebagai persiapan trading untuk sesi London dan New York di hari berikutnya.

### Bagaimana Identifikasinya?
1. Tandai **Tertinggi (High)** dan **Terendah (Low)** antara pukul 14:00 - 20:00 EST.
2. Hitung jarak (pips) antara High dan Low tersebut.
3. **Kaidah Ketat/Lebar**: Jika rentang CBDR ketat (misal kurang dari 30-40 pips pada pasangan mata uang mayor), kemungkinan hari berikutnya akan menjadi **Trend Day** yang panjang. Jika rentangnya sangat lebar, hari berikutnya mungkin akan *choppy* atau konsolidasi.
4. Gunakan Fibonacci Retracement tool untuk mengukur jarak ini dan proyeksikan *Standard Deviation* (1x, 2x, 3x) ke atas dan ke bawah.

---

> [!tip] Kriteria Proyeksi & Trading
> CBDR bukan alat untuk *entry* buta, melainkan untuk memetakan "ke mana" harga akan mencapai batas ekstremnya.

- **Fungsi Proyeksi**: Biasanya, titik tertinggi atau terendah hari itu (Daily High / Daily Low) akan terbentuk pada proyeksi **2 hingga 2.5 kali** rentang CBDR.
- **Entry**: Jangan trading di dalam rentang CBDR jika memungkinkan (karena rentan konsolidasi). Cari *entry* saat harga keluar dari rentang ini dan menciptakan *[[Market Structure Shift]]* di zona Sesi London atau NY.
- **Invalidasi (SL)**: Disertai dengan model *entry* standar (FVG/[[Order Block]]). CBDR hanya membantu memproyeksikan target dan volatilitas.
- **Target (DOL)**: Proyeksi deviasi standar dari rentang CBDR yang sejalan dengan likuiditas struktural (HTF PD Arrays).
