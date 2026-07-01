[Beranda](../index.html) › [Bagian 01 — Pemula Nol](index.html)

Bagian 01 — Pemula Nol

# [[Leverage, Margin, Equity, dan Balance]]

![Gambar materi](images/materi/bagian-01-pemula-nol/06-leverage-margin-equity-balance-1781963571247-1.jpg)

Pernahkah kamu bertanya-tanya, bagaimana mungkin modal cuma Rp1.500.000 ($100) tapi bisa dipakai untuk bertransaksi emas yang nilai aslinya bernilai puluhan juta rupiah? Jawabannya ada pada empat "Mantra Sakti" yang ada di aplikasi tradingmu: **[[Leverage, Margin, Equity, dan Balance]].**

Istilah-istilah ini selalu muncul di layar aplikasi MetaTrader (MT4/MT5) bagian tab "Trade". Pemula biasanya malas memperhatikan angka-angka ini selama belum berubah jadi merah atau biru. Padahal, keempat hal ini adalah nyawa dari akun tradingmu. Mari kita bongkar satu per satu dengan bahasa manusia, bukan bahasa dewa.

## 1. Leverage: "Dongkrak" Modal dari Broker

![Gambar materi](images/materi/bagian-01-pemula-nol/06-leverage-margin-equity-balance-1781963571247-2.jpg)

Bayangkan kamu ingin membeli mobil bekas seharga Rp100 juta untuk dijual lagi. Tapi uang di dompetmu cuma ada Rp1 juta. Mustahil kan? Kecuali... ada orang kaya (Broker) yang bersedia meminjamkanmu sisa Rp99 juta, asalkan kamu titipkan Rp1 jutamu itu sebagai jaminan.

Sistem "meminjam uang sementara" inilah yang disebut **Leverage** (Daya Ungkit). Leverage ditulis dalam bentuk rasio, misalnya 1:100, 1:500, atau 1:1000.

* **Leverage 1:100** 👉 Artinya setiap $1 modalmu punya kekuatan transaksi sebesar $100.
* **Leverage 1:500** 👉 Setiap $1 modalmu punya kekuatan transaksi sebesar $500.

**Kenapa Leverage itu seperti pedang bermata dua?**  
Leverage besar membuatmu bisa membuka lot yang besar meski modalmu kecil. Potensi profit jadi berlipat ganda. TAPI, kalau analisamu salah, modal aslimu yang kecil itu juga akan berlipat ganda lebih cepat habisnya! Leverage membunuh trader pemula yang serakah lebih cepat dari apapun di dunia ini.

## 2. Margin: Uang Jaminan yang Ditahan

![Gambar materi](images/materi/bagian-01-pemula-nol/06-leverage-margin-equity-balance-1781963571247-3.jpg)

Masih ingat cerita beli mobil bekas tadi? Uang Rp1 juta milikmu yang harus **ditahan/dititipkan** ke Broker sebagai jaminan transaksi disebut **Margin** (atau Used Margin).

Setiap kali kamu menekan tombol Buy atau Sell, broker akan langsung menahan sebagian dari uang di akunmu. Uang ini tidak hilang, tapi "dikunci sementara". Begitu kamu menutup transaksi (Close Trade), entah itu profit atau loss, uang jaminan (Margin) itu akan dikembalikan ke saldo utamamu.

**Free Margin (Margin Bebas):** Ini adalah sisa uang di akunmu yang belum dipakai sebagai jaminan. Kalau Free Margin-mu sampai Rp0, artinya kamu sudah tidak bisa membuka posisi baru lagi. Bahkan, kalau terus memburuk, broker akan menutup paksa posisimu secara otomatis. Tragedi ini sering disebut **Margin Call (MC)**.

## 3. Balance: Uang Mati di Akunmu

![Gambar materi](images/materi/bagian-01-pemula-nol/06-leverage-margin-equity-balance-1781963571247-4.jpg)

**Balance** adalah total saldo uangmu *saat kamu tidak punya posisi terbuka (tidak sedang floating)*. Atau dengan kata lain, ini adalah modal awalku ditambah profit/loss dari posisi-posisi yang **sudah ditutup**.

Contoh: Kamu deposit $100. Maka Balance-mu adalah $100. Lalu kamu buka posisi Buy Gold dan sedang floating minus -$20 (belum di-close). Berapakah Balance-mu sekarang? **Tetap $100!**

Loh, kenapa tetap? Karena posisinya belum resmi ditutup. Balance hanya akan berubah detik ketika posisimu ditutup (Close Trade). Jadi jangan bangga dulu kalau melihat floating profit $50 tapi belum di-close, karena itu belum masuk ke Balance-mu.

## 4. Equity: Uang Nyata di Detik Ini (Real-Time)

![Gambar materi](images/materi/bagian-01-pemula-nol/06-leverage-margin-equity-balance-1781963571247-5.jpg)

Kalau Balance itu uang yang sudah resmi hak milikmu, maka **Equity** adalah nilai nyata akunmu detik ini juga, termasuk posisi yang sedang berjalan (floating).

Rumusnya gampang banget:  
**Equity = Balance + Floating Profit (atau - Floating Loss)**

Contoh Kasus:

* Modal awal (Balance): $100.
* Kamu buka posisi Buy Gold dan **sedang floating PROFIT $30**.
* Maka **Equity** kamu detik ini adalah: $100 + $30 = **$130**.
* Sebaliknya, kalau kamu **sedang floating MINUS -$20**.
* Maka **Equity** kamu detik ini adalah: $100 - $20 = **$80**.

**Mana yang Lebih Penting: Balance atau Equity?**  
Banyak trader pemula berbohong pada dirinya sendiri. Mereka punya Balance $1000, tapi sedang menahan Loss -$800. Mereka merasa modalnya masih $1000. **Salah besar!** Modal nyata mereka (Equity) saat itu cuma tinggal $200. Broker dan market hanya peduli pada Equity-mu, bukan Balance-mu. Saat Equity habis, akunmu mati.

## Kesimpulan

![Gambar materi](images/materi/bagian-01-pemula-nol/06-leverage-margin-equity-balance-1781963571247-6.jpg)

Saat kamu sedang trading, biasakan matamu melihat ke arah **Equity** dan **Free Margin**, bukan Balance. Equity adalah cermin kejujuran dari kondisi akunmu hari ini. Jangan pernah menggunakan Leverage terlalu besar yang membuat Margin-mu terkunci maksimal, karena itu artinya kamu sedang mengemudi di jalan tol dengan rem blong.

Materi ini dirangkum dan disusun ulang dari bahan Materi Trading Amy ZIP serta batch PDF ICT/SMC/XAUUSD yang sudah dikirim.

[← Sebelumnya](../bagian-01-pemula-nol/05-lot-pip-point-spread.html)
[Daftar Materi](../daftar-materi.html)
[Selanjutnya →](../bagian-01-pemula-nol/07-stop-loss-take-profit.html)