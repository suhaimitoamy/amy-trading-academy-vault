# [[Supply and Demand vs Order Block]]

> [!info] Ikhtisar
> Secara visual, area **Supply and Demand (SnD)** klasik dan **[[Order Block]] (OB)** ICT terlihat sama: keduanya adalah kotak berwarna di mana harga pernah memantul. Namun, secara filosofis algoritmik, keduanya beroperasi di dunia yang sangat berbeda. Menganggap OB sebagai area SnD biasa adalah alasan utama mengapa *trader SMC* sering menjadi penyumbang likuiditas (*Stop Hunted*).

## 1. Kekurangan SnD Ritel (Relying on History)

Konsep Supply and Demand tradisional (Drop-Base-Drop, Rally-Base-Rally) mengajarkan bahwa jika di masa lalu ada zona harga (*Base*) yang memantulkan harga dengan sangat kuat, maka di masa depan zona itu masih memiliki "sisa pesanan" (*Unfilled Orders*) yang akan memantulkan harga kembali.

**Kelemahan SnD:**
*   SnD murni mengandalkan **Harga (Price)** dan mengabaikan **Waktu (Time)**.
*   SnD mengabaikan **Konteks Likuiditas**. *Trader SnD* akan langsung memasang *Limit Order* di setiap *Base* yang tampak rapi, tanpa peduli apakah *Base* itu berada di dalam jebakan *[[Inducement]]* atau tidak.
*   Sering kali, zona SnD yang terlalu rapi dan jelas secara visual justru merupakan [[Engineered Liquidity]] yang sengaja dibangun [[IPDA]] untuk dihancurkan.

## 2. Keunggulan [[Order Block]] ICT ([[Context is King]])

Dalam ICT, sebuah **[[Order Block]]** BUKANLAH tempat berkumpulnya sisa pesanan tertunda (*Pending Orders*). OB adalah jejak *sponsorship* (sponsor) dari algoritma bank sentral. Sebuah blok *candle* baru bisa disahkan (divalidasi) sebagai [[Order Block]] jika, dan HANYA JIKA, memenuhi syarat-syarat penyerta ini:

1.  **[[Liquidity Sweep]]:** Sebelum [[Order Block]] terbentuk, harus ada pergerakan yang menyapu likuiditas sebelumnya (manipulasi). Jika *Base* terbentuk tanpa menyapu siapa-siapa, itu BUKAN [[Order Block]], melainkan zona SnD ritel lemah.
2.  **Displacement & FVG:** Setelah OB terbentuk, harga harus pergi dari blok tersebut dengan sangat kejam (*Displacement*), meninggalkan [[Fair Value Gap (FVG) Celah Imbalance|FVG]]. Ini membuktikan bahwa institusi sedang aktif melindungi level tersebut.
3.  **[[Market Structure Shift]] (MSS):** OB tersebut harus menjadi penyebab hancurnya sebuah **Intermediate Term High/Low (ITH/ITL)**.
4.  **Waktu (Time):** OB terbaik dibentuk di dalam jendela waktu *[[Killzone]]*.

## 3. Perbedaan Cara Eksekusi

*   **Trader SnD:** Melihat zona Drop-Base-Drop masa lalu -> Langsung pasang *Sell Limit* membabi buta.
*   **Trader ICT ([[Order Block]]):** Melihat [[Order Block]] masa lalu -> Tunggu harga masuk ke blok tersebut pada waktu yang benar (*Time Alignment*) -> Turun ke *Timeframe* kecil (LTF) -> Tunggu *[[Change in State of Delivery (CISD)]]* atau *MSS* terbentuk DI DALAM blok tersebut -> Baru masuk (Eksekusi).

> [!WARNING]
> Jika Anda menemukan sebuah zona Supply yang sempurna secara visual, tetapi tepat di depannya terdapat puncak-puncak yang rata (Equal Highs), zona Supply itu dijamin akan ditebus (dihancurkan) oleh algoritma untuk memanen *Buy Stops* di atas Equal Highs tersebut. [[Order Block]] sejati harus mematikan likuiditas, bukan menciptakan likuiditas di depannya!
