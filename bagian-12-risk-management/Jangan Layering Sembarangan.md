[Beranda](../index.html) › [Bagian 12 — Risk Management](index.html)

Bagian 12 — Risk Management

# [[Jangan Layering Sembarangan]]

![[chart_default_086b91de.svg]]


Pernah melihat *screenshot* profit di grup-grup Telegram di mana layarnya penuh dengan rentetan posisi Buy (warna biru) dari atas sampai bawah? Terlihat keren, bukan? Sayangnya, banyak pemula yang mencoba meniru gaya tersebut tanpa mengerti konsep risikonya, yang pada akhirnya berujung pada kebangkrutan seketika.

Praktik menumpuk posisi berkali-kali di arah yang sama ini disebut dengan **Layering** (atau Averaging). Di bab ini, kita akan membahas kenapa Layering sembarangan—terutama saat posisi sedang merugi (Averaging Down/Martingale)—adalah jalan tol menuju *Margin Call* (MC).

## Kenapa Pemula Suka Melakukan Layering?

![[chart_default_950e2024.svg]]


Penyebab utamanya adalah **Ego (tidak mau mengakui bahwa analisanya salah)**.

Mari kita lihat skenario klasik ini:

1. Kamu yakin emas (XAUUSD) akan naik. Kamu klik "Buy" di harga 2000.
2. Beberapa menit kemudian, harga bukannya naik, malah turun ke 1995 (posisi pertama *floating minus*).
3. Egomu berkata, "Ah, paling ini cuma manipulasi bandar sebelum naik tinggi." Alih-alih melakukan *cut loss*, kamu malah memencet tombol "Buy" lagi di harga 1995. (Ini namanya *Averaging Down*).
4. Harga turun lagi ke 1990. Kamu panik, tapi masih tidak mau rugi. Kamu tambah lagi posisi "Buy" (Layer ke-3) dengan harapan, "Kalau harganya mantul sedikit saja ke 1993, total kerugianku langsung balik modal (BEP)."

**Apa bahayanya?**  
Benar bahwa jika harga memantul, kamu akan cepat balik modal. TAPI, bagaimana jika harga sedang dalam *trend bearish* yang kuat dan terus turun ke 1980? Akumulasi lot dari 3 layer tersebut akan membuat nilai kerugianmu membengkak sangat cepat, jauh melewati batas *[[Risk per Trade]]* (1%) maupun *[[Daily Loss Limit]]* kamu. Dalam hitungan menit, broker akan menutup paksa semua posisimu karena modalmu habis (Margin Call).

**Analogi Feynman:** Anggap kamu sedang mendayung perahu di tengah danau, tiba-tiba perahumu menabrak batu dan bocor sedikit. Air mulai masuk (ini ibarat *floating minus*). Solusi paling logis adalah menambal lubang itu atau melompat keluar dengan pelampung (Cut Loss). Tapi dengan melakukan *Averaging Down*, kamu bukannya menambal, malah secara sengaja **melubangi perahu di tempat lain** dengan harapan ajaib airnya akan keluar lewat lubang baru tersebut. Pada kenyataannya? Perahumu akan tenggelam berkali-kali lipat lebih cepat!

## Beda Averaging Amatir vs Scaling In Profesional

![[chart_default_cf26560a.svg]]


*"Tapi Kak, trader pro di YouTube banyak yang layering juga kok?"*

Hati-hati, yang dilakukan trader pro itu berbeda. Mereka melakukan teknik yang disebut **Scaling In** atau **Pyramiding**. Apa bedanya?

* **Amatir (Averaging Down):** Menambah posisi (Layer) **ketika posisi sebelumnya sedang RUGI**. Ini berarti mereka menggandakan risiko pada keputusan yang sudah terbukti salah.
* **Profesional (Scaling In):** Menambah posisi (Layer) **HANYA ketika posisi sebelumnya SUDAH PROFIT** dan Stop Loss-nya sudah digeser ke titik aman (BEP/Break Even Point). Jadi, kalaupun harga berbalik tiba-tiba, risiko posisi pertama sudah 0%. Mereka hanya menambah muatan pada keputusan yang terbukti benar.

## Aturan Keras di [[Amy FX Academy]]

![[chart_default_df34e3b3.svg]]


Untuk pemula, sangat disarankan untuk disiplin dengan aturan ini:

**Satu Setup = Satu Peluru.** Jangan pernah memencet entry tambahan jika posisi pertamamu sedang merah!

**Bagaimana kalau mau pakai teknik Split Entry?**  
Boleh. Misal, kamu melihat ada 2 area [[Order Block]] yang berdekatan dan kamu ragu harga akan mantul di blok yang mana. Kamu boleh memasang 2 *Limit Order*. **TETAPI, total risiko harus tetap dipecah!**  
Kalau batas rugimu adalah 1% per trade, maka Limit Order pertama risikonya 0.5%, dan Limit Order kedua risikonya 0.5%. Bukan masing-masing 1%. Ini namanya manajemen lot yang cerdas, bukan layering sembarangan.

## Kesimpulan

![[chart_default_7dec90af.svg]]


Layering saat *floating minus* adalah cara paling efisien dan cepat untuk menghanguskan hasil profitmu selama berbulan-bulan hanya dalam satu malam. Terima kerugian kecilmu. Salah analisa itu biasa. Tapi menggandakan uang pada analisa yang salah adalah kebodohan finansial.

Ngomong-ngomong soal posisi merah, mengapa rasanya berat sekali menekan tombol "Close" saat posisi sedang rugi? Kita akan bahas aspek psikologisnya di bab **[[Floating Minus dan Harapan]]**.

Materi ini dirangkum dan disusun ulang dari bahan Materi Trading Amy ZIP serta batch PDF ICT/SMC/XAUUSD yang sudah dikirim.

[← Maksimal Entry per Hari](../bagian-12-risk-management/06-maksimal-entry-per-hari.html)[Daftar Materi](../daftar-materi.html)[Floating Minus dan Harapan →](../bagian-12-risk-management/08-floating-minus-dan-harapan.html)