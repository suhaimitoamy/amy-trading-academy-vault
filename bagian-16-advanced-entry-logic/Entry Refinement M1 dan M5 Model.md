# Entry Refinement: M1 & M5 Model

> [!info] Ikhtisar
> Model **Entry Refinement** adalah teknik untuk mempertajam titik masuk (entry) dari *Higher Timeframe* (HTF) seperti H1 atau M15 ke *Lower Timeframe* (LTF) di M5 dan M1. Tujuannya sederhana: mengecilkan risiko (Stop Loss) dan memaksimalkan *Risk to Reward* (RR).

### 🧐 Apa itu Refinement?
Refinement bukan berarti kita asal tebak pucuk atau akar di M1. Ini adalah proses "menunggu konfirmasi" di timeframe kecil setelah harga menyentuh Area of Interest (POI) di timeframe besar. 

### ❓ Mengapa kita butuh M1 dan M5?
Jika kamu entry di H1 FVG, Stop Loss kamu mungkin butuh 30-50 pips. Dengan turun ke M5, lalu ke M1, kita bisa menemukan *[[Order Block]]* (OB) atau *[[Fair Value Gap]]* (FVG) yang lebih presisi, sehingga SL bisa ditekan menjadi 5-10 pips saja. Ini tentang **algorithmic precision**.

### ⏰ Kapan menggunakannya?
- **Waktu:** Hanya selama Killzones (London 02:00-05:00 EST atau New York 07:00-10:00 EST).
- **Kondisi:** HANYA setelah HTF [[PD Array]] (H1/M15) tersentuh (tapped).

### 🔍 Bagaimana Identifikasinya (M5 vs M1)?
1. **Tunggu HTF Tap:** Biarkan harga masuk ke H1/M15 FVG atau OB.
2. **M5 Narrative Shift:** Turun ke M5. Cari *[[Market Structure Shift]]* (MSS) dengan *displacement* yang jelas (candle bodi tebal, bukan sekadar wick). M5 memberikan kita lampu hijau bahwa arah mulai berbalik.
3. **M1 Precision Entry:** Setelah M5 MSS terbentuk, turun ke M1 untuk mencari M1 FVG atau M1 OB di dalam kaki *displacement* tersebut. Di sinilah kamu meletakkan limit order.

---

### 📋 Kriteria Eksekusi

- **Entry:** Limit order di M1 FVG atau M1 OB yang searah dengan M5 MSS.
- **Invalidasi (SL):** 1-2 pips di bawah *Swing Low* (untuk long) atau di atas *Swing High* (untuk short) yang menciptakan MSS tersebut. Jika level ini ditembus, setup invalid.
- **Target (DOL):** *Unmitigated* HTF Liquidity (Buy Stop Liquidity/BSL atau Sell Stop Liquidity/SSL) atau HTF FVG terdekat.

> [!tip] Pesan Mentor
> Jangan pernah turun ke M1 *sebelum* M5 menunjukkan perubahan struktur (MSS). M1 terlalu berisik (noisy). Jika kamu langsung entry di M1 tanpa konfirmasi M5, kamu hanya akan menjadi likuiditas bagi *Smart Money*. Sabar, biarkan algoritmanya menunjukkan tangannya dulu!
