# [[Position Sizing Saat Volatilitas Tinggi (NFP-FOMC)]]

> [!info] Ikhtisar
> Jika aturan normal Anda adalah mempertaruhkan ( *Risk* ) 1% dari total modal Anda per posisi perdagangan, maka menerapkan aturan baku ini di hari-hari di mana volatilitas meledak (seperti rilis data Non-Farm Payroll atau Rapat FOMC) adalah resep kebangkrutan seketika. Kondisi khusus menuntut ukuran ukuran (*Sizing*) khusus.

## 1. Mengapa Volatilitas Menghancurkan Matematika SL

Pada hari biasa (misal Selasa yang sepi), XAUUSD mungkin membutuhkan waktu 2 jam untuk bergerak sejauh 40 pips.
Pada hari NFP dirilis, XAUUSD bisa bergerak sejauh **200 pips dalam 3 detik**.

Masalahnya:
Anda meletakkan SL di 30 pips dari *entry* Anda.
Jika harga bergerak 200 pips dalam 3 detik, server broker **TIDAK MAMPU** mengeksekusi SL Anda di titik 30 pips. Likuiditas pasar kosong melompong (*Liquidity Void*). Broker baru akan berhasil memotong kerugian Anda di jarak 100 pips atau 150 pips.

Artinya: Niat Anda menanggung risiko 1% (karena SL di 30 pips), pada kenyataannya berubah menjadi kerugian -3% atau -5% karena **Slippage parah**.

## 2. Aturan Sizing Pembelah Volatilitas (Volatility Halving)

Trader ICT profesional sangat sadar akan risiko likuiditas ini. Untuk melindungi modal mereka, mereka menggunakan aturan pembelahan ganda (*Halving Rules*):

*   **Aturan 1: Kurangi Risk Setengah atau Seperempatnya.**
    Jika Anda biasa mengambil risiko 1% per perdagangan, turunkan lot Anda hingga risikonya hanya menjadi **0.5%** atau bahkan **0.25%**. 
    *Alasannya:* Jika terjadi *slippage* parah yang melipatgandakan kerugian Anda sebesar 400%, kerugian 0.25% yang dikali 4 hanyalah 1% (Anda tetap aman di batas kerugian harian normal).
*   **Aturan 2: Lebarkan Jarak Stop Loss Anda.**
    Jangan gunakan SL ketat (seperti 15 pips) di hari-hari NFP. Gunakan SL yang melampaui puncak/lembah mayor sebelumnya (Misal: 50-60 pips). Karena SL Anda dilebarkan, otomatis ukuran **Lot** yang Anda masukkan ke sistem kalkulator harus diperkecil secara signifikan.

## 3. Skenario Paling Aman: Tidak Bertrading (Cash is a Position)

Banyak guru (*mentor*) SMC di internet memamerkan tangkapan layar profit gila-gilaan saat 1 menit berita NFP keluar. Ketahuilah bahwa itu sebagian besar adalah **Judi Murni (Gambling)** atau akun Demo.

Bagi institusi, memiliki modal tunai di akun (*Cash*) tanpa masuk posisi apa pun adalah sebuah keputusan perdagangan (*A Position*).
Di hari-hari dengan volatilitas membunuh (FOMC), biarkan mesin algoritma [[IPDA]] saling membantai selama 15 menit pertama. Biarkan mereka menciptakan *[[Fair Value Gap]]* dan *[[Market Structure Shift]]* baru yang bersih. Setelah volatilitas mereda kembali ke kondisi normal, barulah Anda masuk pasar dengan *Position Sizing* standar 1% Anda tanpa takut disapu *slippage*.

> [!WARNING]
> Manajemen Risiko bukanlah tentang seberapa berani Anda mengambil peluang, melainkan tentang **seberapa lama Anda bisa bertahan hidup** ( *Survivability* ) di dalam permainan ini. Mengurangi lot saat badai adalah tanda kedewasaan absolut seorang *trader*.
