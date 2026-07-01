---
banner: "https://images.unsplash.com/photo-1611974789855-9c2a0a7236a3?q=80&w=2070&auto=format&fit=crop"
banner_y: 0.5
---
# 📖 Buku Jurnal Utama

Selamat datang di pusat evaluasi dan pengembangan diri Anda!
Gunakan halaman ini sebagai indeks untuk melacak seluruh hasil *backtest* dan catatan harian trading Anda.

## 🟩 Konsistensi Jurnal
```dataviewjs
dv.span("**📊 Aktivitas Jurnal Trading**")
const calendarData = {
    year: 2026,
    entries: [],
    showCurrentTrackingWeeks: true,
    colors: {
        blue:        ["#8cb9ff", "#69a3ff", "#428bff", "#1872ff", "#0058e2"],
        green:       ["#c6e48b", "#7bc96f", "#239a3b", "#196127"],
        red:         ["#ff9e9e", "#ff6b6b", "#ff4c4c", "#ff1212"],
        orange:      ["#ffa244", "#fd7f00", "#dd6f00", "#bf6000"],
        pink:        ["#ff96cb", "#ff70b8", "#ff3a9d", "#ee0077"],
        orangeToRed: ["#ffdf04", "#ffbe04", "#ff9a03", "#ff6d02", "#ff2c01"]
    },
    showEmptyWeeks: true
}

for (let page of dv.pages('"Jurnal Harian"').where(p => p.tanggal)) {
    calendarData.entries.push({
        date: page.tanggal,
        intensity: 1,
        content: dv.span(`[](${page.file.name})`)
    })
}

renderHeatmapCalendar(this.container, calendarData)
```

> [!success] Selamat Datang di Markas Baru Anda!
> Obsidian Anda sekarang sudah dilengkapi dengan tema **AnuPpuccin**, grafik *Heatmap*, dan *Banners*! 


## ⚙️ Cara Menggunakan Template Jurnal
1. Buka pengaturan Obsidian (ikon gir), pilih **Core Plugins**, pastikan **Templates** aktif.
2. Di pengaturan plugin **Templates**, atur *Template folder location* ke `Jurnal Harian/Templates`.
3. Mulai buat file baru di folder `Jurnal Harian` dengan nama tanggal hari ini (Contoh: `2026-07-01.md`).
4. Klik tombol **Insert template** di panel kiri (atau tekan `Ctrl+P` -> `Templates: Insert template`), lalu pilih `Template Jurnal Harian`.

---

## 📂 Daftar Entri Jurnal
> Anda bisa meletakkan *link* menuju jurnal harian Anda di bawah ini agar rapi, atau biarkan Obsidian mengaturnya otomatis lewat struktur folder.

- (Contoh) [[2026-july-01 - SL]]
- 
- 

---
> [!info] Tip
> Jika Anda mengalami masa *losing streak* (kalah beruntun), cobalah baca ulang materi `[[Sabar Menunggu Setup]]` dan `[[Penyakit Ego Ingin Selalu Benar]]` sebelum membuka chart lagi keesokan harinya.
