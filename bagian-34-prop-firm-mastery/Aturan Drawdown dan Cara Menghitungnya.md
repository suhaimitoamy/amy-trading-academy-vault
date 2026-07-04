# Aturan Drawdown dan Cara Menghitungnya

> [!info] Ikhtisar
> Untuk lolos Prop Firm, bukan seberapa cepat Anda bisa profit 10%, tapi seberapa disiplin Anda **TIDAK** menyentuh batas kerugian (*Drawdown*).

Ada 2 batas Drawdown utama yang wajib Anda hafal:

## 1. Daily Drawdown (Batas Kerugian Harian)
- Umumnya sebesar **4% hingga 5%** dari *Equity* awal hari.
- **Cara Kerja**: Jika di awal hari (waktu server 00:00) saldo Anda $10,000 dan Daily Limit adalah 5% ($500), maka batas bawah (*Hard Breach*) Anda di hari itu adalah $9,500. Jika *floating* minus Anda menyentuh $9,499.99 walau sedetik saja, akun Anda ditarik (Gagal).
- **Perangkap (Trap)**: Daily Drawdown dihitung dari *Equity* tertinggi harian di beberapa firm. Selalu baca *FAQ* firm yang Anda gunakan (apakah itu *Balance-based* atau *Equity-based*).

## 2. Maximum/Total Drawdown (Batas Kerugian Total)
- Umumnya sebesar **8% hingga 10%** dari saldo awal Anda.
- **Cara Kerja (Static vs Trailing)**:
  - **Static**: Batasnya tetap di 10% dari $10,000 (Gagal jika saldo menyentuh $9,000) dan tidak akan pernah berubah walau Anda sudah profit jadi $12,000.
  - **Trailing**: Batas kegagalan akan naik seiring dengan profit Anda. (Sangat berbahaya jika tidak dipahami).

## Cara Menghindarinya
- Jangan pernah mengambil posisi saat ada berita besar (High Impact News) yang bisa menyebabkan *slippage* melewati Stop Loss Anda.
- Gunakan aturan [[Daily Loss Limit]] pribadi: Berhenti trade jika Anda sudah rugi 2% hari itu (sebelum menyentuh limit 5% dari firm).

---
**Terkait:** [[Manajemen Risiko Khusus Prop Firm]]
