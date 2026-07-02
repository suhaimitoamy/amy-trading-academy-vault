# Advanced Imbalances (BPR dan VI)

> [!info] Ikhtisar
> Di luar [[Fair Value Gap]] (FVG) reguler, terdapat struktur ketidakseimbangan (imbalance) yang sangat kuat karena menunjukkan urgensi tinggi dari Smart Money. Mari kita bedah dua senjata rahasia: **[[Balanced Price Range (BPR)]]** dan **Volume Imbalance (VI)**.

## 1. [[Balanced Price Range (BPR)]]
**Apa itu?**
BPR terjadi ketika pasar bergerak agresif ke satu arah (menciptakan FVG), lalu segera berbalik arah secara agresif dan menembus FVG tersebut dengan FVG berlawanan arah.
Sederhananya: **FVG yang tumpang tindih (overlap) dengan FVG berlawanan**.

**Mengapa ini penting?**
BPR menandakan perubahan pesanan institusional (Orderflow) yang instan. Harga telah "diseimbangkan" (balanced) oleh dorongan berlawanan secara cepat, sehingga area ini menjadi zona pertahanan harga yang sangat kokoh layaknya tembok beton.

**Bagaimana Mengidentifikasinya?**
- Harga turun drastis (Bearish FVG).
- Tak lama kemudian, harga melonjak naik drastis melampaui FVG tersebut (Bullish FVG).
- Area tumpang tindih antara kedua FVG ini adalah BPR.

## 2. Volume Imbalance (VI)
**Apa itu?**
Volume Imbalance terjadi ketika penutupan satu candle dan pembukaan candle berikutnya tidak sejajar, tetapi sumbu (wick) dari kedua candle tersebut saling bersentuhan atau tumpang tindih. Ini meninggalkan "celah body" di antara dua candle.

**Mengapa ini penting?**
Berbeda dengan gap biasa (di mana sama sekali tidak ada transaksi), dalam VI terdapat transaksi (melalui sumbu/wick), tetapi tidak ada volume besar (body candle) yang dikirimkan di area tersebut. Algo [[IPDA]] melihat ini sebagai area yang perlu diseimbangkan dengan volume penuh (body) di masa depan, atau digunakan sebagai titik pantulan sensitif.

> [!tip] Magnet Harga
> Volume Imbalance bertindak seperti magnet harga skala mikro dan sering kali digunakan sebagai zona Entry presisi tinggi (Sniper Entry) saat sejalan dengan Orderflow yang benar.

## Kriteria Eksekusi (Untuk BPR)
- **Entry:** Masuk (Limit Order atau Market) persis ketika harga menyentuh kembali (retrace) ke batas atas BPR (jika Bullish) atau batas bawah BPR (jika Bearish). Jangan harap harga masuk terlalu dalam ke BPR.
- **Invalidasi (SL):** Sedikit di bawah/atas keseluruhan area BPR. Jika BPR ditembus secara penuh (dengan body candle), maka narasi kita salah.
- **Target (DOL):** Swing terdekat ([[Draw on Liquidity]]) atau [[PD Array]] waktu tinggi (HTF) berikutnya.
