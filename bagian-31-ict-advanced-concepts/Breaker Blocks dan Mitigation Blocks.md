# Breaker Blocks dan Mitigation Blocks

Dalam konsep SMC dasar, kita diajarkan bahwa [[Order Block]] (OB) adalah benteng pertahanan yang kuat. Harga akan memantul ketika kembali ke area tersebut. Namun, bagaimana jika benteng tersebut hancur? Bagaimana jika sebuah OB yang sangat jelas justru ditembus (*break*) dengan telak oleh harga? 

Bagi *trader* ritel pemula, ini disebut *Stop Out* (kerugian). Namun dalam konsep ICT tingkat lanjut, **sebuah [[Order Block]] yang gagal adalah pintu masuk baru**. Konsep inilah yang melahirkan *Breaker Blocks* dan *Mitigation Blocks*.

## 1. [[Breaker Block]] (BRK)

![Chart Breaker Block](../assets/images/breaker_block.svg)

Sebuah *[[Breaker Block]]* adalah [[Order Block]] yang gagal menahan harga, di mana kegagalan tersebut sekaligus menciptakan sebuah *[[Market Structure Shift]]* (MSS) dengan terlebih dahulu menyapu likuiditas ([[Liquidity Sweep]]).

### Anatomi Bullish Breaker:
1. Harga bergerak naik membentuk sebuah puncak baru (*High*), lalu turun. Penurunan ini adalah tempat di mana *Bullish [[Order Block]]* klasik terbentuk.
2. Harga mencoba naik lagi tapi tertahan, lalu tiba-tiba turun tajam menembus lembah terendah sebelumnya (**Lower Low**), menyapu likuiditas (*[[Sell Side Liquidity]] Grab*).
3. Setelah menyapu likuiditas di bawah, harga berbalik arah dan **naik secara agresif dengan momentum yang kuat**, menembus puncak tertinggi sebelumnya (menciptakan [[Market Structure Shift]] ke arah atas).
4. Penembusan ke atas ini secara otomatis **menghancurkan Bearish [[Order Block]] terakhir** yang berada di puncak (yang awalnya bertanggung jawab atas penurunan tadi).
5. **Bearish [[Order Block]] yang hancur inilah yang kini berubah wujud menjadi Bullish [[Breaker Block]].** 
6. Ketika harga kembali turun (*pullback*) menguji balok yang hancur ini, balok tersebut kini berfungsi sebagai pijakan *[[Support|support]]* yang sangat kuat untuk *Buy*.

Kunci utama sebuah [[Breaker Block]] adalah **harus ada penyapuan likuiditas (Sweep) sebelum struktur pasar berubah.**

## 2. [[Mitigation Block]] (MB)
*[[Mitigation Block]]* memiliki konsep yang hampir identik dengan *[[Breaker Block]]*, tetapi dengan satu perbedaan fundamental yang sangat penting: **Tidak ada penyapuan likuiditas (Sweep) pada puncak/lembah sebelumnya.**

### Anatomi Bullish Mitigation:
1. Harga membentuk sebuah puncak (*High*).
2. Harga turun membentuk lembah (*Low*).
3. Harga mencoba naik lagi, namun gagal menembus puncak sebelumnya, sehingga hanya menciptakan **Lower High** (*Failure Swing*).
4. Harga kemudian turun dan menembus lembah sebelumnya, menyebabkan Bearish MSS (perubahan struktur ke bawah).
5. Bullish [[Order Block]] terakhir di area lembah yang ditembus tadi kini menjadi **[[Mitigation Block]]**.
6. Ketika harga kembali naik menyentuh area yang ditembus ini, *Smart Money* akan melakukan "Mitigasi" (menutup posisi *Buy* lama mereka yang terjebak dalam kondisi rugi menjadi *Break Even*), dan harga akan memantul kembali ke bawah (Peluang *Sell*).

## Perbedaan Utama dan Hierarki Kekuatan
- **[[Breaker Block]] (BRK)** adalah hasil dari *Stop Hunt* / Manipulasi. Karena *Smart Money* baru saja menjebak banyak orang dan mengumpulkan banyak pesanan dari *[[Liquidity Sweep]]*, dorongan setelahnya akan sangat agresif. Oleh karena itu, **[[Breaker Block]] adalah [[PD Array]] probabilitas tinggi.**
- **[[Mitigation Block]] (MB)** terjadi saat pasar kehabisan tenaga (*Failure Swing*) dan tidak berhasil mengambil likuiditas eksternal. Karena tidak ada bahan bakar dari jebakan, level ini secara probabilitas **lebih lemah dibandingkan [[Breaker Block]]**.

*Pro Tip:* 
Sebuah [[Breaker Block]] akan menjadi setup level *A+* (Sangat Akurat) jika ia bertepatan lokasinya dengan area [[Fair Value Gap]] (FVG). Penyatuan antara Breaker dan FVG di zona harga yang sama sering disebut oleh ICT sebagai **Unicorn Setup**.
