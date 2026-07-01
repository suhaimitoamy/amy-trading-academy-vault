[Beranda](../index.html) › [Bagian 04 — Liquidity](index.html)

Bagian 04 — Liquidity

# Sweep vs Run

![[chart_liquidity_f32c8fce.svg]]


Kita telah mempelajari **Liquidity Sweep** (harga berbalik setelah mengambil likuiditas) dan **Liquidity Run** (harga terus melaju menembus likuiditas). Sekarang, mari kita letakkan keduanya berdampingan. Kemampuan untuk membedakan antara Sweep dan Run secara *real-time* adalah salah satu keterampilan paling berharga yang akan menyelamatkanmu dari banyak kerugian yang tidak perlu (Stop Loss beruntun).

Banyak trader gagal menguasai SMC/ICT karena mereka memperlakukan Sweep sebagai Run, atau memperlakukan Run sebagai Sweep. Jika kamu salah mengidentifikasi, kamu otomatis akan berada di sisi market yang salah (melawan tren atau membeli di pucuk).

## Perbedaan Visual Utama

![[chart_default_3e26985f.svg]]


Cara termudah untuk membedakan keduanya adalah dengan melihat bentuk fisik candle (anatomi candle) tepat pada saat harga berinteraksi dengan garis likuiditas (misalnya Old High atau Equal Lows):

1. **Wick vs Body:**  
   - **Sweep:** Ditandai dengan penolakan (rejection). Candle yang menembus garis likuiditas akan ditarik mundur dan ditutup (close) dengan meninggalkan **ekor (wick) panjang**. Badan candle (body) harus berada kembali di dalam area aman (sebelum batas likuiditas).  
   - **Run:** Ditandai dengan agresi. Candle yang menembus garis likuiditas akan ditutup dengan **badan (body) tebal** secara meyakinkan melewati batas likuiditas tersebut. Ekor yang tertinggal biasanya sangat kecil atau bahkan tidak ada.
2. **Tujuan Pergerakan (Intention):**  
   - **Sweep:** Niat Smart Money murni hanya untuk *mengambil uang (stop loss)*, mengisi pesanan mereka, dan membalikkan arah (reversal).  
   - **Run:** Niat Smart Money adalah melakukan *ekspansi harga (expansion)* menuju target yang lebih jauh, seringkali memvalidasi perubahan struktur pasar (Break of Structure).

## Risiko Salah Identifikasi

![[chart_default_fb200e2f.svg]]


Mengapa membedakan keduanya sangat krusial? Mari kita lihat skenario kesalahan yang umum terjadi pada pemula:

**Kasus 1: Menganggap Run sebagai Sweep.** Harga melesat naik dengan kuat menembus Previous Day High. Kamu melihatnya sekilas dan langsung berasumsi, "Wah ini pasti Sweep, mau turun nih, saya Sell sekarang ah!" Ternyata, candle ditutup full body di atas batas (Liquidity Run). Apa yang terjadi? Kamu baru saja melakukan *counter-trend* (melawan arus) di tengah momentum yang sangat besar. Posisi Sell kamu akan langsung tersapu bersih (terkena SL) karena harga lanjut naik.

**Kasus 2: Menganggap Sweep sebagai Run.** Harga menembus Resistance. Kamu mengira itu Breakout / Run. Kamu langsung entry Buy di pucuk. Beberapa detik kemudian harga ditarik turun drastis, candle ditutup meninggalkan ekor panjang ke atas (Sweep). Kamu pun terjebak membeli di harga paling mahal tepat sebelum market berbalik arah turun (reversal).

## Aturan Emas (SOP): Tunggu Candle Close!

![[chart_default_971b9811.svg]]


Satu-satunya cara agar kamu tidak terjebak dalam dua skenario kesalahan di atas adalah dengan mematuhi satu aturan emas: **Jangan Pernah Menebak Sebelum Candle Ditutup (Wait for the Candle Close).**

Saat sebuah candle sedang bergerak (live), ia bisa terlihat sangat besar dan meyakinkan seperti sebuah Liquidity Run. Namun, 1 menit sebelum waktu candle tersebut habis, algoritma bisa tiba-tiba menariknya kembali dan mengubahnya menjadi sebuah Sweep dengan ekor yang panjang. Kamu tidak akan tahu kebenaran dari pergerakan tersebut sampai jam pada candle tersebut berhenti berdetak.

Oleh karena itu, latih kesabaranmu. Jika kamu melihat harga menyentuh level likuiditas, lipat tanganmu dan tunggu sampai candle selesai (close). Keputusanmu baru dibuat setelah melihat bentuk akhir penutupan candle tersebut.

## Konflik Multi-Timeframe (MTF)

![[chart_default_7eb52222.svg]]


Ini adalah jebakan tingkat menengah. Bagaimana jika di Time Frame M15 (15 Menit) terjadi **Liquidity Run** (close body di luar batas), tetapi di Time Frame H1 (1 Jam) pergerakan itu ternyata hanyalah sebuah **Liquidity Sweep** (meninggalkan wick panjang)?

Jawabannya sederhana: **Higher Time Frame (HTF) Selalu Menang.**

Time frame yang lebih besar membawa bobot yang jauh lebih berat. Jika H1 mengatakan itu adalah Sweep (reversal), maka kamu harus mengabaikan "Run" yang ada di M15. Run di M15 hanyalah sebuah ilusi atau detail kecil dari proses pembuatan ekor (wick) di time frame H1. Inilah mengapa dalam metodologi ICT, kita selalu diminta untuk "top-down analysis", melihat gambaran besar terlebih dahulu sebelum turun ke detail terkecil untuk entry.

**Ringkasan:** Sweep = Candle berbalik meninggalkan ekor (siap reversal). Run = Candle tembus dan close kuat (siap kelanjutan tren). Jangan bertindak sebelum candle close, dan selalu rujuk pada pandangan di Time Frame yang lebih besar (HTF).

Materi ini dirangkum dan disusun ulang dari bahan Materi Trading Amy ZIP serta batch PDF ICT/SMC/XAUUSD yang sudah dikirim.

[← Liquidity Run](../bagian-04-liquidity/08-liquidity-run.html)[Daftar Materi](../daftar-materi.html)[External Liquidity →](../bagian-04-liquidity/10-external-liquidity.html)