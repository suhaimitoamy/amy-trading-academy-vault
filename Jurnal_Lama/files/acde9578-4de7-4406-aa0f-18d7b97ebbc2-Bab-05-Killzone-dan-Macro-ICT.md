# Bab 05 - Killzone dan Macro ICT

## Tujuan Bab

Bab ini menjelaskan `Killzone` dan `Macro ICT` sebagai filter waktu. Pembaca akan belajar bahwa lokasi entry yang bagus tetap membutuhkan waktu yang tepat.

## Penjelasan Sederhana

Tidak semua jam market sama. Ada jam ketika harga cenderung lambat dan acak, ada jam ketika liquidity lebih sering diambil dan price bergerak kuat. Killzone membantu trader fokus pada jam yang lebih aktif.

Macro adalah jendela waktu yang lebih spesifik di dalam session. Fungsinya bukan menebak arah, tetapi menyaring momen ketika setup lebih layak diperhatikan.

## Penjelasan Teknis ICT

`Killzone` adalah window waktu aktif seperti London Killzone dan New York Killzone. Dalam window ini, trader mencari hubungan antara:

- liquidity sweep;
- Judas Swing;
- `MSS` atau `CISD`;
- displacement;
- FVG atau PD Array;
- target liquidity.

`Macro` adalah waktu yang lebih sempit dalam session ketika price sering melakukan delivery atau repricing. Macro tidak mengganti bias. Bias harus ditentukan sebelum macro dimulai.

## Konteks Penggunaan

Killzone dan Macro dipakai untuk:

- menghindari overtrade sepanjang hari;
- menunggu liquidity event pada jam aktif;
- menyaring FVG yang muncul di jam tidak relevan;
- mengatur jadwal trading;
- menentukan apakah setup sudah expired.

Jangan memakai killzone jika pair/instrumen tidak aktif di session tersebut atau saat ada news besar yang mengacaukan spread.

## Cara Membaca di Chart

1. Tentukan timezone chart.
2. Tandai session Asia, London, dan New York.
3. Tandai high/low session sebelumnya.
4. Tandai killzone yang akan diamati.
5. Jangan entry sebelum ada liquidity event.
6. Pada killzone, cari sweep, displacement, dan FVG.
7. Jika setup tidak muncul sampai window selesai, anggap kesempatan lewat.

## Syarat Validasi

Setup dalam killzone valid jika:

- bias sudah ditentukan sebelum window dimulai;
- liquidity objective jelas;
- sweep terjadi di atau dekat killzone;
- displacement muncul setelah sweep;
- retracement ke PD Array terjadi saat setup masih fresh;
- RR masih layak.

## Syarat Invalidasi

Setup lemah jika:

- muncul jauh di luar killzone;
- price sudah mencapai target sebelum entry;
- displacement muncul tanpa liquidity event;
- candle terlalu liar karena news;
- tidak ada retracement yang memberi entry sehat.

## Cara Entry

Entry berbasis killzone biasanya mengikuti urutan:

- tentukan daily bias sebelum session;
- tunggu price mengambil BSL/SSL;
- tunggu MSS/displacement;
- tandai FVG/OB yang terbentuk;
- entry pada retracement ke zone;
- hindari entry jika window sudah lewat atau setup menjadi stale.

Timeframe entry bisa M1, M3, M5, atau M15, tergantung instrumen dan volatilitas. Semakin kecil timeframe, semakin besar noise, sehingga validasi HTF harus lebih kuat.

## Stop Loss dan Invalidation

SL berada di luar sweep high/low atau di luar POI. Setup invalid jika price menembus titik invalidation atau jika waktu setup habis tanpa reaksi.

Expiry logic penting: setup yang muncul di killzone tetapi baru retrace terlalu lama setelah window selesai bisa kehilangan kualitas.

## Take Profit dan Target Liquidity

Target umum:

- high/low session;
- PDH/PDL;
- internal liquidity;
- external liquidity;
- FVG HTF;
- Asia high/low.

Target harus disesuaikan dengan waktu. Menjelang akhir session, jangan memaksakan target terlalu jauh.

## Risk Management

Batasi jumlah trade per killzone. Misalnya maksimal satu atau dua setup valid. Jika sudah loss sesuai batas harian, berhenti. Killzone bukan izin untuk entry berkali-kali.

## Contoh Kondisi di Chart

Bullish: Daily bias bullish. Saat London Killzone, price menyapu Asia low, membentuk displacement bullish, lalu retrace ke M5 FVG. Entry buy diarahkan ke Asia high dan PDH.

Bearish: Daily bias bearish. Saat New York Macro, price menyapu intraday high, lalu M1 membentuk MSS bearish. Entry sell pada retrace ke FVG dengan target intraday low.

## Kesalahan Umum Pemula

- Menganggap semua candle dalam killzone valid.
- Tidak menyesuaikan timezone.
- Entry hanya karena jam sudah masuk killzone.
- Memaksa trade jika setup tidak muncul.
- Mengabaikan target yang sudah tercapai.

## Checklist Sebelum Entry

- Apakah timezone benar?
- Apakah daily bias sudah jelas?
- Apakah liquidity sudah diambil?
- Apakah setup muncul dalam window yang relevan?
- Apakah FVG/POI masih fresh?
- Apakah target masih cukup jauh?

## Checklist Pemahaman

- Saya tahu killzone adalah filter waktu.
- Saya tahu macro bukan sumber bias.
- Saya bisa membedakan setup aktif dan setup expired.
- Saya tidak entry hanya karena jam tertentu.

## Latihan Mandiri

Selama 20 hari historis, tandai London Killzone dan New York Killzone. Catat berapa kali sweep, MSS, dan FVG muncul di dalam window tersebut.

## Ringkasan Bab

Killzone dan Macro membantu memilih waktu. Namun, waktu hanya berguna jika digabung dengan bias, liquidity, displacement, POI, dan risk.

## Hubungan dengan Bab Lain

Bab ini menjadi filter waktu untuk bab berikutnya: `PD Array` dan `Premium-Discount`, yaitu area kerja tempat entry bisa direncanakan setelah timing mendukung.
