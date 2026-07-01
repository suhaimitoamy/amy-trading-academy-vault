[Beranda](../index.html) › [Bagian 29 — Backtest Advanced](index.html)

Bagian 29 — Backtest Advanced

# [[Backtest Per Model Entry]]

![[chart_default_f8882e12.svg]]


Selamat datang di materi **[[Backtest Per Model Entry]]**. Jika Anda sudah sampai di tahap ini, artinya Anda sudah memahami fundamental Smart Money Concepts (SMC) dan Inner Circle Trader (ICT) serta bagaimana mengeksekusi perdagangan secara presisi. Namun, pemahaman teori tanpa pengujian historis yang mendalam adalah ibarat seorang prajurit yang berangkat ke medan perang tanpa pernah berlatih menembak. Di sinilah **Backtest Advanced** mengambil peran krusial, dan kita akan memulainya dengan pendekatan yang sangat spesifik: *[[Backtest Per Model Entry]]*.

Mayoritas \*retail trader\* melakukan backtesting dengan cara yang sangat acak (random). Mereka membuka chart historis, lalu setiap kali melihat harga naik setelah turun, mereka berasumsi "Oh, di sini saya bisa \*buy\*." Ini adalah ilusi \*hindsight bias\* (bias kejadian masa lalu), di mana segalanya terlihat jelas setelah terjadi. Backtest semacam ini tidak memiliki nilai statistik dan hanya akan memberikan rasa percaya diri palsu (false confidence).

## Mengapa Harus "Per Model"?

![[chart_fvg_7dd2cce2.svg]]


Dalam metodologi ICT dan SMC, kita tidak berdagang berdasarkan sekadar "pola" acak. Kita berdagang berdasarkan **Model Entry** yang terstruktur. Model Entry adalah seperangkat aturan yang sangat kaku dan spesifik tentang kondisi apa yang harus terpenuhi sebelum kita menekan tombol \*buy\* atau \*sell\*. Contoh model entry yang populer adalah \*ICT 2022 Mentorship Model\*, \*Market Maker Buy/Sell Model\* (MMXM), \*Turtle Soup\* ([[Liquidity Sweep]]), atau setup \*Silver Bullet\* yang berbasis pada waktu (\*Time/Macro\*).

Melakukan backtest secara spesifik per model berarti Anda mengisolasi satu strategi tertentu dan mengujinya berulang-ulang tanpa mencampurkannya dengan model lain. Jika Anda sedang menguji \*ICT 2022 Model\*, maka Anda HANYA mencari setup yang dimulai dari \*[[Liquidity Sweep]]\*, diikuti oleh \*Market Structure Shift\* (MSS) dengan \*Displacement\* yang kuat, dan kemudian \*return\* ke \*[[Fair Value Gap]]\* (FVG). Jika salah satu syarat ini tidak ada, Anda tidak menganggapnya sebagai setup. Titik.

**Catatan Amy:** Saat melakukan backtest per model, abaikan semua pergerakan harga lain yang terjadi di luar model Anda. Meskipun ada pergerakan 100 pips yang sangat cantik, jika itu tidak memenuhi kriteria model yang sedang Anda uji, anggap saja pergerakan itu tidak ada. Ini akan melatih disiplin visual Anda.

## Langkah-Langkah Backtest Per Model

![[chart_default_75b6bc08.svg]]


Untuk mendapatkan data yang akurat dan bisa diandalkan secara statistik, Anda perlu melakukan proses backtest yang terstruktur. Berikut adalah langkah-langkah esensial dalam mengeksekusi [[Backtest Per Model Entry]]:

### 1. Definisikan SOP (Standard Operating Procedure) Model Secara Tertulis

Sebelum membuka TradingView dan menggunakan fitur \*Replay\*, tuliskan aturan model Anda di atas kertas atau dokumen. Anda harus memiliki variabel yang jelas untuk:

* **Konteks (HTF Narrative):** Apa syarat \*Higher Timeframe\*? Apakah harus searah tren \*Daily\* atau \*4H\*?
* **Waktu ([[Killzone]]):** Pada jam berapa model ini valid dieksekusi? (Misalnya: [[London Session]] 02:00 - 05:00 EST).
* **Setup (Pattern):** Apa yang harus terjadi secara spesifik? (Misal: \*Sweep Asia High\* + \*MSS\* ke bawah).
* **Trigger (Entry):** Di mana letak \*Limit Order\* atau \*Market Execution\* Anda? (Misal: 50% dari \*FVG\*).
* **Invalidation (Stop Loss):** Di mana setup ini dianggap gagal secara mutlak? (Misal: di atas \*swing high\* yang menyebabkan MSS).
* **Target (Take Profit):** Di mana likuiditas atau inefisiensi yang menjadi tujuan harga?

### 2. Kumpulkan Minimal 100 Sampel (Sample Size)

Menguji 10 atau 20 trade tidak akan memberikan Anda gambaran statistik yang valid. Dalam probabilitas, ada yang namanya *Law of Large Numbers* (Hukum Bilangan Besar). Anda membutuhkan minimal 100 sampel data historis untuk melihat \*Win Rate\* asli dan \*Drawdown\* dari model tersebut.

### 3. Dokumentasikan dengan Visual

Jangan sekadar mencatat "Win" atau "Loss" di Excel. Ambil \*screenshot\* (tangkapan layar) dari setiap setup. Ambil gambar dari perspektif \*Higher Timeframe\* (untuk melihat konteks), \*Lower Timeframe\* saat entry terjadi, dan hasil akhirnya (apakah kena TP atau SL). Mengarsipkan gambar-gambar ini akan membangun \*Pattern Recognition\* (pengenalan pola) di otak bawah sadar Anda.

## Menghadapi Fenomena Hindsight Bias

![[chart_default_5c6820af.svg]]


Salah satu tantangan terbesar dalam backtesting adalah Anda sudah tahu harga akan bergerak ke mana jika Anda melihat ujung kanan chart. Untuk mengatasi ini, gunakan fitur *Bar Replay* dan mundurkan harga ke beberapa bulan atau tahun yang lalu. Lakukan analisa lilin demi lilin (candle by candle) seolah-olah Anda berada di \*live market\*.

**Penting:** Jangan pernah memanipulasi data backtest Anda! Jika sebuah setup memenuhi semua SOP Anda tetapi berujung pada kerugian (Loss), catat itu sebagai Loss. Banyak trader pemula yang berbohong pada diri sendiri saat backtest dengan mengatakan "Ah, kalau \*live\* pasti saya tidak entry di sini," demi membuat \*Win Rate\* mereka terlihat sempurna. Ini adalah bunuh diri portofolio!

## Membangun "The One Good Setup"

![[chart_default_38cb66c6.svg]]


Tujuan utama dari Backtest Per Model bukanlah untuk membuktikan bahwa sebuah strategi tidak pernah kalah. Tujuannya adalah untuk membangun **Keyakinan Ekstrem (Extreme Conviction)** pada satu model spesifik. Ketika Anda sudah melihat sebuah model bekerja menghasilkan profit sebanyak 70 kali dari 100 percobaan historis, Anda tidak akan lagi ragu atau gemetar saat model tersebut muncul di akun \*live\* Anda.

Bruce Lee pernah berkata, *"Saya tidak takut pada orang yang berlatih 10.000 tendangan masing-masing satu kali, tapi saya takut pada orang yang berlatih satu tendangan sebanyak 10.000 kali."* Dalam trading, inilah esensi dari penguasaan. Jadilah spesialis di satu atau dua Model Entry, kuasai kebiasaannya, ketahui kapan model tersebut cenderung gagal, dan ketahui kondisi \*market\* seperti apa yang memberikan probabilitas tertingginya.

Materi ini disusun berdasarkan standar eksekusi lanjutan Smart Money Concepts (SMC) & Inner Circle Trader (ICT).

[← Scaling In dan Scaling Out](../bagian-28-trade-management-advanced/03-scaling-in-dan-scaling-out.html)
[Daftar Materi](../daftar-materi.html)
[Valid Win dan Invalid Win →](02-valid-win-dan-invalid-win.html)