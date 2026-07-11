# Bab 04 - Judas Swing dan Session Manipulation

## Tujuan Bab

Bab ini menjelaskan `Judas Swing`, yaitu gerakan awal session yang sering memancing trader masuk ke arah yang salah sebelum price bergerak ke arah utama.

## Penjelasan Sederhana

Judas Swing adalah gerakan jebakan. Harga tampak seperti mau breakout, membuat trader ritel ikut masuk, lalu harga berbalik setelah liquidity diambil.

Dalam bahasa sederhana: market seperti memberi arah palsu dulu sebelum menunjukkan arah yang lebih penting.

## Penjelasan Teknis ICT

Dalam ICT, Judas Swing sering terjadi di sekitar pembukaan session seperti London Open atau New York Open. Judas Swing biasanya mengambil liquidity dari:

- Asia high;
- Asia low;
- PDH;
- PDL;
- intraday high/low;
- equal highs/equal lows.

Setelah liquidity diambil, trader menunggu perubahan delivery berupa `MSS`, `CISD`, atau displacement berlawanan sebelum mencari entry.

## Konteks Penggunaan

Judas Swing dipakai saat:

- Asia range sudah terbentuk;
- ada high/low obvious;
- session London atau New York baru aktif;
- daily bias mendukung reversal setelah sweep;
- target liquidity berlawanan masih tersedia.

Judas Swing tidak dipakai saat market sudah bergerak terlalu jauh, target harian sudah tercapai, atau session tidak punya volatility cukup.

## Cara Membaca di Chart

1. Tandai Asia high dan Asia low.
2. Tandai PDH dan PDL.
3. Amati price saat London atau New York open.
4. Tunggu price menyapu salah satu sisi liquidity.
5. Perhatikan apakah price gagal bertahan di luar level itu.
6. Tunggu displacement berlawanan.
7. Cari retracement ke FVG atau OB.
8. Entry hanya jika target berlawanan masih jelas.

## Syarat Validasi

Judas Swing valid jika:

- terjadi pada session aktif;
- menyapu liquidity yang jelas;
- muncul rejection atau failure to continue;
- ada MSS atau displacement berlawanan;
- entry berada di PD Array yang logis;
- target berlawanan masih punya jarak.

## Syarat Invalidasi

Judas Swing invalid jika:

- sweep langsung lanjut menjadi true breakout;
- tidak ada displacement berlawanan;
- price kembali masuk range tanpa arah;
- target sudah terlalu dekat;
- setup muncul di luar session aktif;
- news membuat candle terlalu ekstrem.

## Cara Entry

Untuk bullish Judas:

- price menyapu Asia low atau SSL;
- tunggu MSS bullish di LTF;
- cari bullish FVG atau OB;
- entry pada retrace ke area tersebut;
- SL di bawah low sweep;
- TP ke Asia high, intraday high, PDH, atau BSL.

Untuk bearish Judas:

- price menyapu Asia high atau BSL;
- tunggu MSS bearish;
- cari bearish FVG atau OB;
- entry pada retrace;
- SL di atas high sweep;
- TP ke Asia low, intraday low, PDL, atau SSL.

Jangan entry saat candle sweep masih berjalan. Tunggu candle close dan tanda perubahan delivery.

## Stop Loss dan Invalidation

SL logis berada di luar titik Judas. Jika bullish, di bawah low manipulasi. Jika bearish, di atas high manipulasi.

Setup batal jika price kembali menembus titik sweep dengan displacement kuat ke arah breakout awal.

## Take Profit dan Target Liquidity

Target utama biasanya sisi range berlawanan:

- Asia high atau Asia low;
- PDH atau PDL;
- EQH atau EQL;
- internal liquidity sebelum external liquidity.

Ambil partial jika target pertama dekat dan masih ada target lanjutan.

## Risk Management

Judas Swing bisa sangat menarik, tetapi sering membuat trader terlalu cepat entry. Gunakan risiko kecil, tunggu trigger, dan hindari mengejar price jika displacement sudah terlalu jauh.

## Contoh Kondisi di Chart

Bullish: London menyapu Asia low, candle kembali masuk range, lalu M5 membuat MSS bullish. Price retrace ke FVG. Entry buy ditargetkan ke Asia high.

Bearish: New York menyapu PDH, gagal lanjut naik, lalu M1/M5 membuat displacement bearish. Retrace ke bearish FVG menjadi area entry dengan target PDL.

## Kesalahan Umum Pemula

- Entry hanya karena Asia high/low disapu.
- Tidak menunggu MSS.
- Mengabaikan daily bias.
- Menjual setiap sweep high walau market sangat bullish.
- Membeli setiap sweep low walau market sangat bearish.

## Checklist Sebelum Entry

- Apakah session aktif?
- Apakah liquidity yang disapu jelas?
- Apakah price gagal bertahan setelah sweep?
- Apakah ada MSS/displacement?
- Apakah area entry jelas?
- Apakah SL dan target logis?

## Checklist Pemahaman

- Saya tahu Judas Swing adalah manipulation, bukan entry otomatis.
- Saya bisa membedakan Judas dan true breakout.
- Saya tahu target biasanya sisi liquidity berlawanan.
- Saya tahu harus menunggu confirmation.

## Latihan Mandiri

Pilih 10 hari chart. Tandai Asia high/low, lalu lihat apa yang terjadi saat London dan New York. Catat apakah terjadi Judas, breakout valid, atau range.

## Ringkasan Bab

Judas Swing adalah gerakan manipulasi session. Entry terbaik bukan di candle sweep, tetapi setelah sweep terbukti gagal dan price memberi displacement berlawanan.

## Hubungan dengan Bab Lain

Bab ini melanjutkan PO3. Bab berikutnya membahas `Killzone` dan `Macro`, yaitu waktu spesifik untuk menilai apakah Judas atau setup ICT lain layak diperhatikan.
