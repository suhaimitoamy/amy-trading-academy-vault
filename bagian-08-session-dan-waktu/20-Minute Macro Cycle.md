# [[20-Minute Macro Cycle]]

> [!info] Ikhtisar
> Jika Siklus 90-Menit adalah jarum jam di [[IPDA]], maka **Siklus 20-Menit (The 20-Minute Macro)** adalah jarum detiknya. Ini adalah algoritma yang mengontrol formasi likuiditas *Intraday* mikroskopis. Jendela makro 20-menit ini adalah alasan mengapa sebuah *setup* FVG gagal atau berhasil tepat di menit tertentu. Rahasia ini diajarkan oleh ICT di seri inti 2022.

## 1. Anatomi Jendela 20-Menit (The Macro Window)

Di dalam setiap Sesi (seperti London atau New York [[Killzone]]), terdapat jendela waktu berdurasi persis **20 menit** di mana [[IPDA]] diaktifkan untuk secara khusus **mengincar likuiditas (Stop Hunt)** atau **mengirim harga menuju [[PD Array]]**.

Ini bukan acak, ini adalah waktu di mana mesin dijalankan ( *Hard-Coded* ).
**Jendela 20-Menit Makro New York yang Paling Berbahaya:**
*   **08:50 - 09:10 EST** (Menjelang pembukaan saham AS. Ini adalah area Manipulasi/Jebakan terbesar dari semua makro).
*   **09:50 - 10:10 EST** (Sering kali menetapkan puncak/lembah sesi pagi).
*   **10:50 - 11:10 EST** (Ekspansi pamungkas sebelum pasar beristirahat untuk makan siang).
*   **11:50 - 12:10 EST** (Masuknya zona mati / *Lunch Hour*, sering terjadi konsolidasi berantakan).
*   **13:50 - 14:10 EST** (Bangkitnya sesi sore, inisiasi awal distribusi sesi siang).
*   **14:50 - 15:10 EST** (*Power Hour* akhir, Makro mematikan untuk *Silver Bullet*).

## 2. Cara Kerja (Fase Spoofing)

Apa yang dilakukan mesin di dalam jendela 20 menit ini?
1.  **5 Menit Pertama (Spoofing):** Algoritma menipu arah. Jika makro tersebut diprogram untuk turun (Mencari SIBI/Sell), harga tiba-tiba melesat NAIK sangat cepat di awal menit. Tujuannya membakar semua ritel yang masuk prematur.
2.  **10 Menit Tengah (The Execution):** Mesin mencapai Target Ekstrem (*Old High*). *Reversal* sesungguhnya terjadi. [[IPDA]] menciptakan *Displacement* dan membentuk FVG.
3.  **5 Menit Terakhir (The Setup):** Mesin selesai membantai, dan mulai menenangkan harga untuk melakukan (*Retest*) ke FVG yang baru terbentuk. **Di sinilah Anda mengeksekusi TEPAT WAKTU.**

## 3. Aturan Sinkronisasi Eksekusi (Timing Constraint)

Trader SMC ritel akan menembak sebuah FVG di jam berapapun. Trader ICT (Sniper) **HANYA** akan menembak FVG jika ia berada di dalam Jendela Makro.

*   **Penyatuan Kritis:** Jika Anda memiliki *Old High* harian sebagai target likuiditas, Anda menduga [[IPDA]] akan menyapunya ( *Stop Hunt* ). Tunggu sampai jarum jam memasuki salah satu Jendela Makro di atas (Misalnya tepat pukul 09:50 EST). 
*   Jika penyapuan itu terjadi DI DALAM jendela 20 menit, dan FVG dibentuk, itu adalah *Setup God-Tier*.
*   Jika penyapuan dan FVG terjadi di zona mati (Misal 11:30 EST, di luar jendela Makro), hindari sama sekali. Algoritma [[IPDA]] sedang tertidur, pergerakan tersebut hanyalah *noise* (kebisingan fluktuasi acak) dari algoritma penjaga (*Market Maker algos*).

> [!TIP] The Sniper Drill
> Gambarlah kotak kuning tipis di *TradingView* Anda yang membentang tepat di waktu makro (misal 09:50 hingga 10:10). Jika pergerakan CHoCH ( *Change of Character* / *MSS* ) Anda terjadi di LUAR kotak kuning tersebut, batalkan rencana perdagangan Anda hari itu.
