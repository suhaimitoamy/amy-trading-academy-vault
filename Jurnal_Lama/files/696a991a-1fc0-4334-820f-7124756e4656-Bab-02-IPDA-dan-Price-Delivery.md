# Bab 02 - IPDA dan Price Delivery

## Tujuan Bab

Bab ini menjelaskan `IPDA` dan `Price Delivery` sebagai fondasi cara melihat pergerakan harga dalam pendekatan ICT. Pembaca akan belajar bahwa market tidak cukup dibaca sebagai candle naik turun, tetapi sebagai proses perpindahan harga dari satu liquidity menuju liquidity lain.

## Penjelasan Sederhana

Harga sering terlihat acak karena kita hanya melihat candle terakhir. Dalam kerangka ICT, harga dibaca seperti rute pengantaran. Ada titik awal, ada area yang dituju, ada jalur yang dilewati, dan ada area yang perlu diseimbangkan kembali.

Jika harga bergerak terlalu cepat, ia sering meninggalkan area yang belum efisien. Area itu bisa berupa `FVG`, `liquidity void`, atau imbalance. Price kemudian bisa kembali ke area tersebut untuk melakukan repricing sebelum melanjutkan arah.

## Penjelasan Teknis ICT

`IPDA` atau `Interbank Price Delivery Algorithm` digunakan sebagai kerangka untuk memahami bagaimana price dikirim dari satu area ke area lain. Dalam konteks belajar, IPDA bukan indikator yang muncul di chart. IPDA adalah cara berpikir bahwa price delivery cenderung berkaitan dengan:

- liquidity yang belum diambil;
- imbalance yang belum diseimbangkan;
- dealing range aktif;
- premium dan discount;
- PD Array;
- session dan time window;
- perubahan order flow melalui `MSS`, `CISD`, atau displacement.

Price delivery yang sehat biasanya memiliki narasi: liquidity diambil, price bergerak impulsif, meninggalkan imbalance, lalu retrace ke area yang masuk akal sebelum menuju objective berikutnya.

## Konteks Penggunaan

IPDA dipakai untuk membaca konteks besar, bukan untuk menekan entry secara langsung. Konsep ini berguna saat:

- menentukan `draw on liquidity`;
- membaca apakah market sedang menuju `IRL` atau `ERL`;
- memahami kenapa harga kembali ke FVG atau OB;
- memilih target Take Profit;
- menilai apakah pergerakan harga masih efisien atau sudah mulai kehilangan arah.

Jangan memakai IPDA sebagai alasan entry jika belum ada lokasi, trigger, dan invalidation.

## Cara Membaca di Chart

Langkah praktis:

1. Tandai swing high dan swing low utama.
2. Tentukan dealing range aktif.
3. Tandai liquidity di atas dan bawah range.
4. Cari area imbalance seperti `FVG` atau liquidity void.
5. Lihat apakah harga bergerak dari discount ke premium atau dari premium ke discount.
6. Amati apakah price sudah mengambil liquidity terdekat.
7. Tentukan apakah target berikutnya adalah internal liquidity atau external liquidity.

## Syarat Validasi

Pembacaan IPDA lebih valid jika:

- ada liquidity objective yang jelas;
- price bergerak dari area yang masuk akal dalam dealing range;
- displacement meninggalkan imbalance;
- retracement menuju PD Array terjadi secara wajar;
- session mendukung delivery;
- target berikutnya belum tercapai.

## Syarat Invalidasi

Pembacaan menjadi lemah jika:

- target liquidity sudah diambil sebelum entry;
- price bergerak di tengah range tanpa objective;
- FVG sudah berkali-kali diisi dan kehilangan kualitas;
- terjadi reversal structure yang membatalkan bias;
- news membuat price bergerak abnormal tanpa validasi teknis.

## Cara Entry

IPDA sendiri bukan entry model. Entry baru dicari setelah narasi delivery terbentuk.

Untuk buy:

- cari kondisi price berada di discount;
- tunggu SSL atau sell-side liquidity diambil;
- tunggu displacement bullish atau MSS;
- cari retrace ke bullish FVG, OB, atau PD Array;
- entry hanya jika target BSL masih terbuka.

Untuk sell:

- cari kondisi price berada di premium;
- tunggu BSL atau buy-side liquidity diambil;
- tunggu displacement bearish atau MSS;
- cari retrace ke bearish FVG, OB, atau PD Array;
- entry hanya jika target SSL masih terbuka.

## Stop Loss dan Invalidation

Untuk buy, Stop Loss logis berada di bawah low yang menjadi titik invalidation, biasanya di bawah sweep low atau di bawah POI. Untuk sell, Stop Loss logis berada di atas sweep high atau di atas POI.

Ide invalid jika price menembus POI tanpa reaksi, membentuk displacement berlawanan, atau target utama sudah dicapai sebelum entry aktif.

## Take Profit dan Target Liquidity

Target ditentukan dari struktur delivery:

- TP1: internal liquidity terdekat;
- TP2: external liquidity;
- target tambahan: PDH, PDL, EQH, EQL, HTF swing, atau unfilled imbalance.

Jangan menargetkan area yang tidak didukung liquidity. Target yang terlalu jauh tanpa dasar hanya membuat profit berubah menjadi loss.

## Risk Management

Gunakan risiko kecil karena IPDA adalah kerangka, bukan jaminan arah. Jika jarak SL terlalu besar dibanding target, trade dilewati. Jika RR tidak layak, tunggu setup lain.

## Contoh Kondisi di Chart

Bullish: H1 membentuk dealing range. Harga turun ke discount dan menyapu SSL. Setelah itu muncul displacement bullish yang meninggalkan FVG. Price retrace ke FVG lalu bergerak ke internal high. Ini contoh delivery dari SSL menuju BSL.

Bearish: Price berada di premium dan menyapu EQH. Setelah sweep, muncul displacement bearish dan FVG. Retrace ke FVG menjadi area entry potensial dengan target SSL di bawah range.

## Kesalahan Umum Pemula

- Menganggap IPDA sebagai indikator entry.
- Menentukan target tanpa liquidity.
- Entry sebelum sweep atau displacement.
- Membeli di premium hanya karena melihat candle bullish.
- Menjual di discount hanya karena candle bearish.

## Checklist Sebelum Entry

- Apakah dealing range jelas?
- Apakah price berada di premium atau discount yang tepat?
- Apakah liquidity sudah diambil?
- Apakah displacement valid?
- Apakah ada PD Array untuk entry?
- Apakah target liquidity belum tercapai?

## Checklist Pemahaman

- Saya memahami IPDA sebagai kerangka delivery.
- Saya bisa membedakan area asal dan area tujuan price.
- Saya tahu FVG dan imbalance bukan entry otomatis.
- Saya bisa menjelaskan kenapa target harus berbasis liquidity.

## Latihan Mandiri

Ambil 20 contoh chart. Tandai:

- dealing range;
- liquidity yang diambil;
- imbalance yang ditinggalkan;
- retracement;
- target berikutnya.

Tulis apakah delivery-nya bersih atau berantakan.

## Ringkasan Bab

IPDA membantu membaca alur price delivery. Entry baru dicari setelah liquidity, displacement, POI, dan target sudah saling mendukung.

## Hubungan dengan Bab Lain

Setelah memahami price delivery, bab berikutnya membahas `Power of 3`, yaitu cara membaca urutan accumulation, manipulation, dan distribution dalam candle atau sesi tertentu.
