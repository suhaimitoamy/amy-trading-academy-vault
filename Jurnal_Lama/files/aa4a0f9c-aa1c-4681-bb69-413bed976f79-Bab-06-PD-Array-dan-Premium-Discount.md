# Bab 06 - PD Array dan Premium Discount

## Tujuan Bab

Bab ini membahas cara memilih area kerja berdasarkan `PD Array`, `premium`, `discount`, dan `equilibrium`. Tujuannya agar pembaca tidak entry di sembarang FVG atau OB, tetapi memahami lokasi harga di dalam dealing range.

## Penjelasan Sederhana

PD Array bisa dipahami sebagai daftar area penting yang mungkin dipakai harga untuk bereaksi. Premium dan discount membantu menjawab apakah area itu mahal atau murah. Untuk buy, pembaca sebaiknya mencari area yang relatif murah. Untuk sell, area yang relatif mahal lebih sehat.

## Penjelasan Teknis ICT

Dalam ICT, `PD Array` mencakup referensi seperti `FVG`, `OB`, `breaker`, `mitigation block`, `BPR`, `CE`, `rejection block`, `liquidity void`, `NWOG`, `NDOG`, dan previous high/low. Area tersebut tidak dipakai secara acak. Area dinilai dari posisinya terhadap dealing range. `Premium` berada di atas equilibrium, `discount` berada di bawah equilibrium. Buy cenderung lebih sehat di discount, sell cenderung lebih sehat di premium.

## Konteks Penggunaan

Konsep ini dipakai setelah dealing range jelas dan sebelum entry. Jika trader belum tahu range mana yang sedang dipakai, premium-discount bisa menyesatkan. Gunakan konsep ini saat sudah ada HTF bias, liquidity objective, dan event seperti sweep atau displacement.

## Cara Membaca di Chart

Langkah praktis:

1. Pilih swing high dan swing low yang membentuk dealing range aktif.
2. Tarik Fibonacci dari low ke high untuk bullish range atau high ke low untuk bearish range.
3. Tandai level 50 persen sebagai equilibrium.
4. Bagi area menjadi premium dan discount.
5. Cari PD Array yang berada di zona yang tepat.
6. Abaikan POI yang berada di lokasi buruk walaupun bentuknya menarik.
7. Tunggu trigger di LTF sebelum entry.

## Syarat Validasi

PD Array valid jika berada di zona premium/discount yang selaras dengan bias, berasal dari displacement yang jelas, masih fresh, punya target liquidity, dan tidak terlalu jauh dari invalidation. Validasi makin kuat jika ada confluence antara FVG, OB, CE, atau breaker.

## Syarat Invalidasi

PD Array invalid jika berada di tengah range tanpa keunggulan lokasi, sudah terlalu sering disentuh, terbentuk tanpa displacement, target sudah tercapai, atau price menembus area tanpa reaksi yang berarti.

## Cara Entry

Untuk buy, cari PD Array di discount setelah SSL sweep atau displacement bullish. Entry bisa dilakukan pada retrace ke bullish FVG, OB, CE, atau breaker dengan trigger rejection atau LTF confirmation. Untuk sell, cari PD Array di premium setelah BSL sweep atau displacement bearish. Jangan entry hanya karena harga menyentuh area; tunggu bukti reaksi.

## Stop Loss dan Invalidation

Untuk buy, SL diletakkan di bawah low yang membatalkan ide atau di bawah batas POI. Untuk sell, SL diletakkan di atas high yang membatalkan ide atau di atas batas POI. Jika price menutup kuat melewati PD Array dan tidak menunjukkan rejection, setup invalid.

## Take Profit dan Target Liquidity

Target awal bisa internal liquidity terdekat. Target lanjutan bisa external liquidity, PDH, PDL, EQH, EQL, atau HTF swing. Target harus tersedia sebelum entry. Jangan entry jika target pertama terlalu dekat sehingga RR buruk.

## Risk Management

Gunakan PD Array untuk memperbaiki lokasi entry, bukan untuk membenarkan trade berisiko besar. Jika jarak SL terlalu lebar, kecilkan lot atau lewati trade. Minimal RR harus dihitung sebelum entry.

## Contoh Kondisi di Chart

Bullish: price berada di discount setelah menyapu SSL. M5 displacement meninggalkan FVG yang overlap dengan OB. Entry buy dicari saat retrace ke area overlap dengan target range high.

Bearish: price berada di premium setelah menyapu EQH. Bearish FVG terbentuk dari displacement. Entry sell dicari saat retrace ke FVG dengan target PDL.

## Kesalahan Umum Pemula

- Menggunakan semua FVG sebagai entry.
- Tidak menentukan dealing range.
- Buy di premium karena candle terlihat bullish.
- Sell di discount karena candle terlihat bearish.
- Menganggap confluence banyak selalu berarti valid.

## Checklist Sebelum Entry

- Dealing range jelas?
- Price berada di premium/discount yang tepat?
- PD Array berasal dari displacement?
- Liquidity sudah diambil?
- Target masih tersedia?
- Invalidation jelas?
- RR layak?

## Checklist Pemahaman

- Saya bisa menentukan equilibrium.
- Saya tahu buy lebih sehat di discount dan sell lebih sehat di premium.
- Saya tahu PD Array bukan entry otomatis.
- Saya bisa memilih POI yang paling relevan.

## Latihan Mandiri

Ambil 20 contoh dealing range. Tandai premium, discount, equilibrium, lalu pilih maksimal dua PD Array terbaik di setiap contoh. Tulis alasan kenapa area lain diabaikan.

## Ringkasan Bab

PD Array membantu memilih area kerja, sedangkan premium-discount membantu menilai kualitas lokasi. Entry terbaik muncul saat area, waktu, liquidity, dan structure saling mendukung.

## Hubungan dengan Bab Lain

Bab ini menjadi dasar untuk OTE dan Fibonacci ICT, karena OTE pada dasarnya adalah cara memanfaatkan retracement di area discount atau premium yang lebih presisi.
