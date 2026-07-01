[Beranda](../index.html) › [Bagian 06 — ICT Core](index.html)

Bagian 06 — ICT Core

# [[Change in State of Delivery (CISD)]]

![[chart_default_a1170c1c.svg]]


Setelah memahami bahwa algoritma itu "mengirimkan harga" ([[Price Delivery]]), pertanyaan selanjutnya adalah: **Kapan pengiriman itu berubah arah?** Di sinilah kita mempelajari salah satu konsep terpenting untuk mengidentifikasi awal mula pembalikan arah, yaitu **[[Change in State of Delivery (CISD)]]**.

## Apa Itu CISD?

![[chart_default_1e59eb92.svg]]


Secara harfiah, CISD berarti "Perubahan Status Pengiriman". Ini adalah momen kritis ketika dominasi pembeli beralih ke penjual, atau sebaliknya. Dalam ICT, ini ditandai oleh bagaimana **candle terakhir sebelum pembalikan** dipecahkan (di-break) oleh harga yang berlawanan.

Kalau sebelumnya algoritma sedang dalam mode "Sell Program" (mengirim harga ke bawah untuk mencari diskon), lalu tiba-tiba terjadi CISD ke atas, maka algoritma telah berpindah ke "Buy Program" (mengirim harga ke atas untuk mencari premium/BSL).

**Feynman Analogy:** Bayangkan sebuah kereta barang sedang melaju kencang ke Selatan. Tiba-tiba kereta itu direm mendadak di stasiun besar, lalu kepalanya diputar dan mulai melaju ke Utara. CISD adalah "momen tepat saat kepala kereta berhasil diputar dan mulai bergerak ke arah baru".

## Mendeteksi CISD di Chart

![[chart_default_e75465dd.svg]]


Bagaimana cara melihatnya secara visual? Kuncinya ada pada melihat *body candle*, bukan sekadar sumbu (*wick*/*tail*).

* **Jika harga sedang turun (Down Trend):** Perhatikan candle bearish (merah/hitam) terakhir. Saat ada candle bullish (hijau/putih) yang berhasil **ditutup (Close) di atas harga open/high candle bearish terakhir tersebut**, itulah yang disebut [[CISD Bullish]]. Algoritma telah berhenti menjual dan mulai membeli.
* **Jika harga sedang naik (Up Trend):** Perhatikan candle bullish terakhir. Saat ada candle bearish yang **ditutup (Close) di bawah harga open/low candle bullish terakhir tersebut**, itu adalah [[CISD Bearish]]. Algoritma beralih ke mode jual.

## Perbedaan CISD dan MSS (Market Structure Shift)

![[chart_default_8fcbd9fb.svg]]


Banyak trader bingung antara CISD dan Market Structure Shift (MSS) yang akan kita pelajari nanti. Sederhananya:

**CISD terjadi LEBIH CEPAT daripada MSS.** CISD hanya melihat pecahnya satu atau dua candle spesifik ([[Order Block]]), sedangkan MSS harus menembus Swing High atau Swing Low (Struktur Pasar). Oleh karena itu, CISD adalah tanda-tanda pertama bahwa market ingin berbalik arah, sebelum strukturnya benar-benar bergeser.

**Penting:** Jangan jadikan semua CISD sebagai sinyal Entry! CISD yang valid HANYA terjadi di dalam area **POI HTF (Point of Interest Higher Timeframe)** atau setelah **[[Liquidity Sweep]] (sapuan likuiditas)**. Kalau CISD terjadi di tengah-tengah chart tanpa konteks, itu kemungkinan besar jebakan (fake out).

## Cara Menggunakan CISD

![[chart_default_d174ab8b.svg]]


1. Tunggu harga masuk ke area FVG atau OB di Timeframe Besar (misal H1 atau H4).
2. Turun ke Timeframe Kecil (misal M15 atau M5).
3. Amati dengan sabar. Jangan langsung Buy saat harga menyentuh POI.
4. Tunggu sampai terjadi **Change in State of Delivery** di Timeframe Kecil tersebut.
5. Setelah CISD terkonfirmasi, barulah kamu mencari FVG kecil yang ditinggalkan untuk melakukan Entry yang presisi.

Di bab selanjutnya, kita akan membedah secara spesifik bagaimana bentuk [[CISD Bullish]] dan [[CISD Bearish]] di chart agar kamu lebih mahir mengenalinya.

Materi ini dirangkum dan disusun ulang dari bahan Materi Trading Amy ZIP serta batch PDF ICT/SMC/XAUUSD yang sudah dikirim.

[← Price Delivery](../bagian-06-ict-core/04-price-delivery.html)
[Daftar Materi](../daftar-materi.html)
[CISD Bullish →](../bagian-06-ict-core/06-cisd-bullish.html)