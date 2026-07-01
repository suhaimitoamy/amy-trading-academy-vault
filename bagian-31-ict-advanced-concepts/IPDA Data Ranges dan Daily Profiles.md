# IPDA Data Ranges dan Daily Profiles

![[chart_consolidation_fe0783d8.svg]]


Untuk menangkap tren besar dan terhindar dari *choppy market* (pasar membingungkan) pada *timeframe* kecil, seorang *trader* tingkat lanjut wajib melihat kalender algoritma dari lensa sudut lebar. ICT mengenalkan dua elemen prediktif dalam *top-down analysis*: **IPDA Data Ranges** (Rentang Data Algoritma) dan **Daily Profiles** (Model Profil Harian).

## 1. IPDA Data Ranges (Lookback Periods)

![[chart_consolidation_bcbe9c5c.svg]]

Algoritma antar bank tidak melihat chart dalam rentang 1 tahun atau 5 tahun seperti *swing trader* teknikal. Algoritma (IPDA) diprogram pada matriks *lookback* tetap. Mereka melihat kembali riwayat harga pada hitungan mundur 20 hari, 40 hari, dan 60 hari dari hari kalender saat ini (tidak termasuk akhir pekan).

### Aturan 20-40-60:
- **Rentang 20 Hari:** Menentukan tren jangka pendek yang sangat agresif. Jika dalam siklus 20 hari terakhir pasar terus naik, maka setiap penurunan adalah rejeki mencari posisi beli (*Discount*).
- **Rentang 40 Hari:** Menentukan tren jangka menengah yang mengendalikan alur narasi bulanan (*Institutional Narrative*). Ini acuan utama *swing trader*.
- **Rentang 60 Hari:** Siklus makro teratas.

Setiap kali Anda menganalisis *Daily Timeframe* (D1), hitunglah mundur 20 *candle* ke belakang dan tandai titik *Highest High* dan *Lowest Low*-nya. Algoritma saat ini hampir dipastikan tertarik secara magnetis pada salah satu sisi likuiditas dari 20 hari terakhir (tergantung dari konteks [[Market Maker Models (MMXM) Peta Besar Pengiriman Harga]]).

## 2. Daily Profiles (Model Profil Pembentukan Harga Harian)

![[chart_default_7d5a92dc.svg]]

Hari pergerakan harga tidak terbentuk secara acak. ICT memetakan beberapa pola profil yang berulang setiap harinya berdasar bias struktur.

### Standard Trend Profile (Buy/Sell Day)
- Jika bias dari *IPDA 20-day* adalah **Bullish**, maka model hari standar adalah: Harga dibuka (Midnight NY), harga turun tipis memburu stoploss awal pagi (membentuk *Low of the Day* di sesi London - [[Killzones dan True Day Open]]), lalu berekspansi memanjang naik sisa hari, dan ditutup di dekat harga tertingginya.

### Seek and Destroy Profile
- Ini adalah kondisi "Hari Penghancur". Profil ini sering muncul sebelum berita besar rilis (seperti NFP) atau di tengah konsolidasi HTF.
- Karakteristik: Harga akan naik membobol *Buy Side Liquidity*, lalu seketika berbalik turun menghancurkan *Sell Side Liquidity*, lalu naik lagi. 
- *Rule:* Jika Anda mendeteksi profil ini (harga hanya naik-turun kencang tanpa arah menembus batas), **JANGAN TRADE**. Profil ini diprogram algoritma untuk melikuidasi *trader* ritel dari kedua sisi, tak peduli Anda Buy atau Sell. 

### Konsolidasi Expansion (Accumulation-Manipulation-Distribution)
Model tertua dari konsep dasar ICT, yakni kerangka [[Power of Three]]. Profil ini sangat stabil untuk diperdagangkan karena memiliki ciri urutan: Range Asia sempit, manipulasi palsu di London, pengeboman arah asli di sesi New York.

Dengan memadukan *IPDA Lookback 20-day* untuk menentukan arah (*Bias*), dan mencocokkan *Daily Profiles* untuk hari itu, eksekusi masuk *entry* Anda pada sesi yang tepat tak akan pernah meleset jauh dari bayangan para institusi perbankan.
