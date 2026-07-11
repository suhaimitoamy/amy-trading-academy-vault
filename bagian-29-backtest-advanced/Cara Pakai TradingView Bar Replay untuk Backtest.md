# [[Cara Pakai TradingView Bar Replay untuk Backtest]]

> [!info] Ikhtisar
> Banyak trader menganggap *backtesting* hanyalah tentang menggulir (*scroll*) grafik ke kiri dan mencari pola yang berhasil. Itu BUKAN *backtesting*, itu adalah **Hindsight Bias** (merasa pintar setelah kejadian berlalu). Untuk menguji apakah mental dan sistem ICT Anda benar-benar berfungsi, Anda WAJIB menggunakan fitur **Bar Replay** di *TradingView*.

## 1. Mengapa Menggulir Biasa itu Berbahaya?

Saat Anda menggulir grafik ke kiri dan melihat sebuah *[[Order Block]]*, mata Anda secara tidak sadar SUDAH melihat pergerakan harga di sebelah kanannya yang melesat naik. Otak Anda akan berkata, *"Oh ya, [[Order Block]] ini sangat valid, buktinya harga naik."* 

Padahal, jika Anda berada di momen tersebut secara *real-time* (tanpa melihat masa depan), Anda mungkin saja tidak berani menekan tombol *Buy* karena *candle* yang turun ke OB tersebut sangat merah dan menakutkan (*Displacement* palsu).

## 2. Cara Kerja Bar Replay (Simulasi Real-Time)

Fitur *Bar Replay* memotong grafik masa depan sehingga layar Anda benar-benar kosong di sebelah kanan, memaksa Anda mengambil keputusan di tengah ketidakpastian.

**Langkah-langkah Eksekusi (Khusus Akun Premium/Pro TV):**
1.  Klik ikon **Replay** (gambar panah putar balik) di menu atas *TradingView*.
2.  Sebuah garis merah vertikal (pisau potong) akan muncul. Tarik garis ini ke tanggal masa lalu (Misal: 1 bulan yang lalu tepat sebelum NFP).
3.  Klik kiri. Semua *candle* di sebelah kanan garis akan lenyap. Anda kini "terjebak" di masa lalu.
4.  Lakukan analisis *Top-Down* Anda: Tarik *Old High/Low*, tandai *[[Killzone]]*, cari FVG.
5.  Gunakan tombol **Play** (berjalan otomatis) atau tombol **Forward 1 Bar** (berjalan satu lilin setiap kali diklik) untuk memajukan waktu perlahan-lahan.

## 3. Aturan Emas Backtesting ICT

Untuk membuat sesi *Bar Replay* Anda menghasilkan data statistik yang valid, patuhi aturan ini:
*   **Kejujuran:** Jika harga menembus *Stop Loss* khayalan Anda, CATAT itu sebagai *Loss* (Rugi) di jurnal Anda. Jangan mengklik tombol "Undo" dan memundurkan *Replay* lagi dengan berkata *"Ah, harusnya saya SL-nya agak lebih bawah"*.
*   **Lakukan Paper Trading:** *TradingView* memiliki fitur *Paper Trading*. Tautkan akun *Paper Trading* Anda, dan gunakan fitur *Limit Order* atau *Market Execution* saat Anda sedang melakukan *Bar Replay*. Dengan begitu, kalkulasi PnL (Profit and Loss) Anda akan tercatat secara matematis.
*   **Fokus pada [[Killzone]] Saja:** Jangan menekan *Play* dan memaksa diri menebak setiap gerakan *candle*. Percepat (*Fast Forward*) putaran *Replay* saat berada di luar sesi (misal saat *Asian Range*), dan hentikan kecepatannya kembali ke mode per-bar hanya saat jam menyentuh 02:00 EST (London Open) atau 08:30 EST (NY Open).

> [!CAUTION]
> Lakukan minimum **100 kali setup eksekusi** (Sample Size) di *Bar Replay* sebelum Anda berani mempertaruhkan satu sen pun uang sungguhan menggunakan konsep ICT yang baru Anda pelajari. Jika hasil akhir 100 *trade* tersebut minus, Anda belum siap.
