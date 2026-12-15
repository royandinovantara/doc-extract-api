# doc-extract-api

Ekstraksi data terstruktur (total, tanggal, item) dari foto struk Indonesia.

## Status
Tahap baseline selesai. Tahap berikutnya: model LayoutXLM, API, dan deploy.

## Baseline (CORD validation, 50 struk)
| Metode | Total exact match | Total ditemukan |
|---|---|---|
| Tesseract tanpa preprocessing | ...% | ...% |
| Tesseract + preprocessing | ...% | ...% |

## Temuan error utama
- (tulis 3 poin dari analisis error)

## Rencana
OCR yang lebih kuat (PaddleOCR) → LayoutXLM → FastAPI → Docker → CI/CD → AWS