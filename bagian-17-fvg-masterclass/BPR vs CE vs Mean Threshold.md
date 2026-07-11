# [[BPR vs CE vs Mean Threshold]]

> [!info] Ikhtisar
> Ketiga istilah ini (*Balanced Price Range, Consequent Encroachment*, dan *[[Mean Threshold]]*) semuanya membahas satu angka magis dalam algoritma [[IPDA]]: **Level 50%**. [[IPDA]] terobsesi dengan titik keseimbangan (50%). Namun, ketiga istilah ini diterapkan pada objek *[[PD Array]]* yang berbeda-beda. Jangan sampai tertukar penggunaannya!

## 1. Consequent Encroachment (CE) - 50% dari Celah/Bayangan

**Objek:** Digunakan pada kotak **[[Fair Value Gap]] (FVG)** atau bayangan panjang **Wick/Tail**.

*   **Definisi:** CE adalah titik persis 50% dari keseluruhan rentang celah (FVG) atau rentang bayangan (*Wick*).
*   **Cara Ukur:** Gunakan Fibonacci, tarik dari batas atas FVG ke batas bawah FVG (atau dari pangkal *wick* ke ujung *wick*). Garis 0.5 (50%) di tengah itulah CE.
*   **Perilaku Harga:** Jika sebuah FVG (atau *wick* penyapu) valid dan dilindungi oleh *Smart Money*, harga paling jauh HANYA akan menusuk hingga ke level CE (50%) ini, lalu segera berbalik arah. Jika *body candle* ditutup (*Close*) melampaui level CE, FVG tersebut hampir pasti telah **bocor/gagal** dan akan berubah menjadi *Inversion FVG*.

## 2. [[Mean Threshold]] (MT) - 50% dari Badan Blok

**Objek:** Digunakan pada **[[Order Block]] (OB)** atau **Breaker/[[Mitigation Block]]**.

*   **Definisi:** MT adalah titik persis 50% dari keseluruhan rentang **BADAN (Body)** [[Order Block]]. (Ingat: ICT murni sering kali mengukur *[[Order Block]]* HANYA pada *body*-nya, mengabaikan *wick*).
*   **Cara Ukur:** Tarik Fibonacci dari harga *Open* hingga harga *Close* dari *candle [[Order Block]]* tersebut. Titik tengahnya (50%) adalah [[Mean Threshold]].
*   **Perilaku Harga:** Logikanya persis sama dengan CE. Sebuah *[[Order Block]]* dinyatakan kuat dan valid memegang kendali jika harga (*retracement*) tidak pernah ditutup di bawah (melewati) level [[Mean Threshold]]-nya.

## 3. [[Balanced Price Range (BPR)]] - 50% Ganda (Tumpang Tindih)

**Objek:** Digunakan pada dua buah **FVG** yang saling berhadapan.

*   **Definisi:** BPR bukanlah titik ukur, melainkan sebuah zoba unik. BPR terjadi ketika harga naik menciptakan Bullish FVG raksasa, lalu seketika harga terjun ke bawah (*Displacement* ke bawah) menciptakan Bearish FVG raksasa **tepat di area harga yang sama**.
*   **Hasil:** Anda kini memiliki kotak FVG Naik dan kotak FVG Turun yang saling tumpang tindih. Area tempat mereka berpotongan (tumpang tindih) disebut *Balanced Price Range* (Area Harga Seimbang).
*   **Perilaku Harga:** Karena harga sudah melesat naik dan turun ke area yang sama dengan brutal, algoritma menganggap area tersebut sudah "Lunas/Seimbang". Akibatnya, BPR bertindak seperti tembok baja. Harga sering kali memantul dari BPR dan bahkan **tidak sanggup mencapai titik CE (50%)** dari BPR tersebut karena saking kuatnya penolakan algoritma di zona lunas ini.

> [!WARNING] Kesalahan Umum
> *   Jangan menyebut 50% dari [[Order Block]] sebagai "CE". Sebutlah "[[Mean Threshold]]".
> *   Jangan menyebut 50% dari FVG sebagai "[[Mean Threshold]]". Sebutlah "CE".
> Kesalahan istilah ini tampak remeh, namun di komunitas ICT garis keras, ini menunjukkan tingkat kedalaman literasi teori pengiriman harga Anda.
