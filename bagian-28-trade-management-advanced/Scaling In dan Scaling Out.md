[Beranda](../index.html) › [Bagian 28 — Trade Management Advanced](index.html)

Bagian 28 — Trade Management Advanced

# [[Scaling In dan Scaling Out]]

![[chart_default_66008cd6.svg]]


Selamat datang di puncak pembelajaran **Trade Management Advanced**! Pada materi sebelumnya, kita telah membahas seni mengambil *Partial TP* dan memutuskan kapan harus *Hold* atau *Close Manual*. Sekarang, kita akan belajar bagaimana cara trader institusional dan *hedge fund* memanipulasi ukuran lot mereka untuk memaksimalkan keuntungan dan meminimalisir risiko. Teknik ini disebut **Scaling In** dan **Scaling Out**.

Sebagai peringatan awal: Teknik ini sangat *advanced*. Jangan mencoba melakukan *Scaling In* jika kamu belum konsisten menghasilkan profit dengan satu lot *fixed* (ukuran tetap) dan belum menguasai pembacaan struktur pasar (Market Structure) dengan tajam. Kesalahan dalam *Scaling In* bisa menghancurkan akunmu lebih cepat dari apapun.

## 1. Apa Itu Scaling Out?

![[chart_default_e4a1a1d6.svg]]


Kita mulai dari yang paling mudah dan paling aman terlebih dahulu: **Scaling Out**. Secara sederhana, *Scaling Out* adalah bentuk lain dari *Partial TP* yang dilakukan secara bertahap. Alih-alih menutup satu kali 50% lot di tengah jalan, kamu mencicil penutupan posisi seiring harga bergerak semakin dekat ke target akhir.

### Kenapa Harus Scaling Out?

Pernahkah kamu pasang Final TP di 1.1050, lalu harga naik sampai 1.1048 (kurang 2 pips lagi), dan tiba-tiba harga berbalik arah 180 derajat menghantam Stop Loss atau Break Even? Tentu rasanya sangat menyakitkan. *Scaling Out* dirancang tepat untuk mengatasi masalah ini.

Daripada menaruh semua harapan pada satu garis target final, kita "memanen" keuntungan di sepanjang perjalanan. Misalnya kamu Buy 1 Lot EURUSD. Saat harga mencapai *[[Internal Liquidity]]* pertama (RR 1:2), kamu *Scaling Out* 0.3 lot. Saat harga menyentuh *[[Fair Value Gap]]* (RR 1:3), kamu *Scaling Out* lagi 0.3 lot. Sisanya (0.4 lot) dibiarkan menuju target akhir.

**Kelebihan Scaling Out:** Menghilangkan tekanan mental, menjamin profit masuk ke kantong, dan melindungi dari penolakan (rejection) tak terduga di area target.

## 2. Apa Itu Scaling In? (Pyramiding)

![[chart_default_2068f5c9.svg]]


Inilah teknik rahasia yang membedakan trader biasa dengan trader legendaris. **Scaling In** (juga dikenal sebagai *Pyramiding*) adalah tindakan **MENAMBAH ukuran posisi (lot) pada trade yang SEDANG PROFIT**.

**Peringatan Keras (Martingale/Averaging vs Scaling In):**  
*Retail trader* sering kali melakukan kebodohan dengan menambah posisi saat harga sedang *floating loss* (rugi). Ini disebut *Averaging Down* atau *Martingale*. Ini adalah resep pasti menuju *Margin Call (MC)*.  
  
Dalam SMC/ICT, kita **TIDAK PERNAH** menambah posisi saat rugi. Kita hanya menambah posisi saat analisa kita terbukti **BENAR** dan harga bergerak searah dengan kita.

### Mekanika Scaling In ala SMC

Bagaimana cara menambah posisi dengan aman? Syarat mutlaknya adalah: **Risiko total tidak boleh bertambah.** Kamu menggunakan profit yang sedang berjalan (floating profit) untuk mendanai risiko pada posisi tambahan (entry kedua). Berikut adalah langkah-langkahnya:

1. **Entry Pertama (Initial Entry):** Kamu Buy di [[Order Block]] H1. Risiko awal: 1% dari modal.
2. **Konfirmasi (Displacement & BOS):** Harga melesat naik, memberikan profit RR 1:2. Terjadi *Break of Structure (BOS)* di timeframe M15 yang sangat jelas.
3. **Amankan Posisi Pertama:** Pindahkan Stop Loss posisi pertama ke Break Even (Risk = 0%).
4. **Entry Kedua (Scale-In):** Harga *pullback* (koreksi) membentuk [[Order Block]] M15 baru. Kamu melakukan Buy lagi di sana dengan risiko 1% (atau 0.5%).
5. **Kenapa ini aman?** Jika harga tiba-tiba berbalik turun dan menyentuh kedua SL kamu, posisi pertama rugi 0% (karena sudah BE), dan posisi kedua rugi 1%. Total kerugianmu HANYA 1%, sama persis dengan risiko awalmu sebelum *Scaling In*! Namun, jika harga terus naik, kamu sekarang memiliki DUA posisi yang berjalan searah. Keuntunganmu akan meledak (eksponensial).

## 3. Kapan Waktu Terbaik untuk Scaling In?

![[chart_default_1a5f6467.svg]]


Tidak setiap pergerakan harga cocok untuk di-*Scale In*. Kita membutuhkan kondisi pasar yang sangat spesifik, yaitu kondisi **High Probability Expansion** atau tren yang sangat kuat.

### A. Saat Harga Berada dalam "Delivery State" yang Kuat

Dalam teori ICT, ada masa di mana harga berpindah dari area *Consolidation* menuju area *Expansion*. Jika kamu berhasil menangkap awal *Expansion* ini, setiap kali harga kembali untuk menutup *[[Fair Value Gap]] (FVG)* atau menguji *[[Order Block]]*, itu adalah peluang emas untuk melakukan *Scale In*.

### B. Setelah [[London Session]] Mencetak High/Low of the Day

Jika kamu trading di sesi New York (NY [[Killzone]]), dan kamu melihat bahwa *[[London Session]]* telah mencetak *Low of the Day* (LOD) yang valid, maka *pullback* yang terjadi di sesi NY adalah waktu yang sempurna untuk *Scaling In*, karena target akhirnya ([[Draw on Liquidity]]) biasanya sangat jauh, seperti *Daily High* hari sebelumnya.

### C. Model Penambahan Lot yang Menurun (The Pyramid)

Aturan emas dalam *Pyramiding* adalah: posisi tambahan harus selalu **LEBIH KECIL** atau maksimal sama dengan posisi sebelumnya. Jangan membalik piramida!

* **Entry 1 (Bawah):** 1.0 Lot
* **Entry 2 (Tengah):** 0.5 Lot
* **Entry 3 (Atas):** 0.25 Lot

Jika kamu membuat entry atas lebih besar (misal 2.0 Lot), maka koreksi kecil saja akan langsung menghapus semua profit dari entry 1 dan 2. Bentuklah piramida yang kokoh di bawah, bukan piramida terbalik yang mudah runtuh.

## 4. Menggabungkan [[Scaling In dan Scaling Out]]

![[chart_default_cbd13aaf.svg]]


Trader tingkat dewa menggabungkan kedua teknik ini secara bersamaan. Mari kita lihat simulasinya:

**Langkah 1:** Buy 1 Lot EURUSD. Harga naik (Profit). Pindahkan SL ke BE.  
**Langkah 2:** Harga membentuk swing baru dan menembus resisten (BOS). Kamu melakukan *Scaling In* dengan Buy 0.5 Lot. Total lot berjalan: 1.5 Lot.  
**Langkah 3:** Harga mencapai *Target Likuiditas Pertama*. Kamu melakukan *Scaling Out* dengan menutup 0.5 Lot dari posisi awal. Kini kamu telah mengantongi profit, dan masih menyisakan 1.0 Lot (0.5 dari posisi pertama, 0.5 dari posisi kedua) yang dibiarkan berlari ke *Final TP*.  
**Langkah 4:** Pindahkan semua SL dari sisa posisi ke bawah swing low terakhir (Trailing Stop).

**Catatan Amy:** Jangan terburu-buru menerapkan teknik ini. *Scaling In* membutuhkan kemampuan psikologi baja karena kamu akan sering melihat harga "pullback" mendekati titik *break even*-mu sebelum melanjutkan kenaikan. Jika mentalmu belum siap melihat fluktuasi profit yang besar (swinging PNL), fokuslah pada *Scaling Out* terlebih dahulu.

## Kesimpulan Bagian Trade Management Advanced

![[chart_default_958b6ed3.svg]]


Selamat! Kamu telah menyelesaikan salah satu bagian tersulit dan paling krusial dalam trading profesional. Kita telah belajar bahwa masuk ke pasar (Entry) hanyalah 10% dari pekerjaan. 90% sisanya adalah bagaimana kamu mengelola trade tersebut: Mengamankan modal dengan *Partial TP* dan *Break Even*, bersikap objektif kapan harus *Hold* atau *Close Manual*, dan meledakkan potensi keuntungan menggunakan strategi *Scaling In & Out*.

Jadikan konsep-konsep ini sebagai bagian dari *Trading Plan* tertulismu. Disiplin adalah kunci. Jangan pernah bernegosiasi dengan aturan yang telah kamu buat sendiri. Sampai jumpa di bab selanjutnya, di mana kita akan mulai merangkai semua kepingan puzzle ini menjadi satu sistem trading (Trading Plan) yang utuh dan mekanikal.

Materi ini disusun berdasarkan standar eksekusi lanjutan Smart Money Concepts (SMC) & Inner Circle Trader (ICT).

[← Kapan Hold dan Close Manual](02-kapan-hold-dan-close-manual.html)
[Daftar Materi](../daftar-materi.html)
[Backtest Per Model Entry →](../bagian-29-backtest-advanced/01-backtest-per-model-entry.html)