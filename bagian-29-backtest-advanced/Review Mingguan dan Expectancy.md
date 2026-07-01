[Beranda](../index.html) › [Bagian 29 — Backtest Advanced](index.html)

Bagian 29 — Backtest Advanced

# [[Review Mingguan dan Expectancy]]

![[chart_default_12c9aa92.svg]]


Selamat datang di materi **[[Review Mingguan dan Expectancy]]**. Salah satu rahasia terbesar yang membedakan antara 1% \*trader\* elit yang konsisten mencetak profit (\*funded trader\* atau manajer \*prop firm\*) dengan 99% \*retail trader\* yang selalu kehilangan uang adalah pada rutinitas pasca-perdagangan mereka. \*Trader\* amatir selesai trading pada hari Jumat, menutup laptop, dan melupakan pasar hingga Senin pagi. Di sisi lain, \*trader\* profesional mendedikasikan waktu di akhir pekan untuk melakukan kalibrasi menyeluruh. Inilah tahap puncak dari **Backtest Advanced**.

Dalam materi ini, kita akan membahas dua komponen vital yang harus ada dalam kehidupan seorang \*trader\* profesional: Proses *Weekly Review* ([[Review Mingguan]]) dan pemahaman mendalam tentang *Trading Expectancy* (Harapan Matematis).

## Proses [[Review Mingguan]] (Weekly Review)

![[chart_default_4c1ada13.svg]]


[[Review Mingguan]] adalah waktu di mana pasar tutup (akhir pekan), sehingga Anda terbebas dari tekanan \*live market\*. Anda bisa melihat segalanya dengan kepala dingin dan lensa objektivitas. Tujuan dari proses ini bukan untuk menyesali kerugian, melainkan untuk mengumpulkan data, mengidentifikasi kesalahan, dan mempersiapkan peta jalan (\*roadmap\*) untuk minggu berikutnya.

### 1. Audit Eksekusi dan Jurnal (Micro Level)

Langkah pertama adalah membuka [[Jurnal Trading]] Anda. Tinjau kembali seluruh posisi yang Anda ambil dari hari Senin hingga Jumat. Kategorikan kembali apakah \*trade\* tersebut merupakan *Valid Win, Valid Loss, Invalid Win*, atau *Invalid Loss* (seperti yang dibahas pada materi sebelumnya). Jika terdapat dominasi \*Invalid Loss\*, tanyakan pada diri sendiri: "Emosi apa yang memicu pelanggaran SOP ini? Apakah karena FOMO? Apakah karena ingin cepat \*recovery\*?" Catat pola kesalahan Anda, lalu buat aturan pencegahan untuk minggu depan.

### 2. Studi Kasus Setup yang Terlewat (Missed Opportunities)

Selain \*trade\* yang Anda eksekusi, pelajari juga \*setup\* A+ yang terjadi namun **terlewatkan** oleh Anda. Analisis mengapa Anda melewatkannya. Apakah karena Anda sedang tidak fokus? Apakah karena Anda takut masuk? Atau karena pergerakannya terjadi di luar jam (\*[[Killzone]]\*) Anda? Menandai setup-setup ideal yang terlewat akan memperkuat \*pattern recognition\* di otak Anda.

### 3. Kalibrasi Bias Makro (Macro Level)

Langkah selanjutnya adalah membersihkan chart (Hapus semua \*drawings\*) dan mulai melakukan Top-Down Analysis ulang. Lihat \*Weekly Chart\* (Grafik Mingguan) dan \*Daily Chart\* (Grafik Harian). Di mana \*[[Draw on Liquidity]]\* (DOL) selanjutnya? Apakah minggu depan akan cenderung \*bullish\*, \*bearish\*, atau sekadar \*consolidation\*? Tandai \*Key Levels\* (seperti \*Daily FVG\* atau \*Weekly Old High/Low\*) yang akan menjadi POI Anda minggu depan. Anda sedang membuat \*blueprint\* pertempuran.

**Catatan Amy:** Jangan pernah memulai hari Senin tanpa \*Weekly Review\*. Anda akan tersesat di tengah hiruk-pikuk \*Lower Timeframe\* karena Anda tidak memiliki peta dari \*Higher Timeframe\*. \*Failing to plan is planning to fail.\*

## Memahami Trading Expectancy (Harapan Matematis)

![[chart_default_678924c7.svg]]


Setelah Anda melakukan \*Backtest\* yang disiplin dan mencatat hasil eksekusi dalam Jurnal Mingguan, Anda akan mendapatkan data yang dapat digunakan untuk menghitung **Trading Expectancy**. Konsep ini adalah "Holy Grail" yang sesungguhnya dalam dunia finansial.

Expectancy atau Nilai Harapan adalah rata-rata keuntungan (atau kerugian) yang secara teoritis akan Anda hasilkan untuk setiap satu dolar yang Anda risikokan, berdasarkan metrik kinerja historis sistem Anda. Casino di Las Vegas tidak pernah takut pada penjudi yang menang besar semalam, karena Casino tahu bahwa mesin \*roulette\* mereka memiliki *Expectancy Positif*. Dalam jangka panjang, matematikalah yang akan menang.

### Rumus Expectancy

Rumus dasar untuk menghitung expectancy adalah:

**Expectancy = (Win Rate % × Average Win Size) - (Loss Rate % × Average Loss Size)**

Mari kita gunakan contoh nyata:

* Anda memiliki *Win Rate* sebesar **40%** (artinya Anda lebih sering rugi daripada untung). Maka *Loss Rate* Anda adalah **60%**.
* Anda menggunakan rasio Risk to Reward rata-rata **1:3**.
* Artinya, setiap kalah (Average Loss) Anda kehilangan **1R** (misal: $100).
* Setiap menang (Average Win) Anda mendapatkan **3R** (misal: $300).

Mari kita hitung Expected Value-nya dalam R (Risk):

Expectancy = (0.40 × 3R) - (0.60 × 1R)

Expectancy = (1.2R) - (0.6R)

**Expectancy = +0.6R**

Apa arti dari **+0.6R** ini? Artinya, **setiap kali Anda menekan tombol eksekusi (meskipun hasilnya loss nantinya), secara statistik sistem Anda baru saja mencetak keuntungan rata-rata sebesar 0.6R**. Jika Anda merisikokan $100 per trade, rata-rata sistem Anda menghasilkan $60 per eksekusi dalam jangka panjang yang sangat panjang (ratusan trade).

**Penting:** Rahasia dari SMC dan ICT bukanlah memiliki \*win rate\* 90%. Rahasianya adalah menangkap asimetri risiko. Jika Anda disiplin memotong kerugian dengan cepat (-1R) dan membiarkan keuntungan mengalir menuju target likuiditas terdekat (+3R hingga +5R), sistem Anda akan memiliki expectancy positif yang tidak bisa dihancurkan, bahkan jika \*win rate\* Anda turun hingga 35%.

## Berpikir dalam Rangkaian Eksekusi (Thinking in Probabilities)

![[chart_order_block_08ed40ea.svg]]


Ketika Anda sudah mengetahui dan meyakini bahwa Anda memiliki *Positive Expectancy* dari hasil backtest dan [[Review Mingguan]] Anda, psikologi Anda akan berubah secara fundamental. Anda tidak akan lagi menangis saat terkena \*Stop Loss\*. Anda tidak akan gemetar ketakutan setelah mengalami 3 kali \*loss\* berturut-turut.

Anda akan memahami hukum probabilitas sebagaimana Mark Douglas mengajarkannya dalam buku *Trading in the Zone*. Bahwa hasil dari satu \*trade\* secara individu bersifat acak (\*random\*), tetapi hasil dari rangkaian 20, 50, atau 100 \*trade\* dapat diprediksi secara statistik. Tugas Anda hanyalah muncul setiap hari, menekan tombol tanpa ragu saat Model Entry A+ Anda muncul, mengeksekusi sistem dengan disiplin layaknya mesin pencetak uang, lalu melakukan \*review\* di akhir minggu untuk memastikan mesin tersebut tetap berjalan tanpa \*error\*.

Materi ini disusun berdasarkan standar eksekusi lanjutan Smart Money Concepts (SMC) & Inner Circle Trader (ICT).

[← Valid Win dan Invalid Win](02-valid-win-dan-invalid-win.html)
[Daftar Materi](../daftar-materi.html)
[A+ FVG Setup →](../bagian-30-a-plus-setup-library/01-a-plus-fvg-setup.html)