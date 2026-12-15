# Analisis Error Baseline (Tesseract + regex)

Hasil: exact match total 45,83% (22/48). 19 struk tanpa total terdeteksi, 7 struk salah nilai.

## Temuan
1. **Total tidak terdeteksi** (contoh idx 1): kata "TOTAL" tidak muncul di teks OCR.
2. **Angka rusak oleh OCR** (idx 8): `11,700` terbaca `W700`; subtotal di baris lain terbaca benar.
3. **Noise di ujung baris** (idx 37): aturan "ambil angka terakhir" memilih `1` dari `7,000 «1`; `70,000` juga kehilangan satu nol.

## Rencana perbaikan
- OCR lebih kuat (PaddleOCR) untuk mengurangi salah baca.
- Pilih angka berformat ribuan valid, bukan sekadar angka terakhir.
- Validasi silang: total vs subtotal vs (tunai − kembali).
- Model berbasis layout (LayoutXLM) agar tidak bergantung pada kata kunci.