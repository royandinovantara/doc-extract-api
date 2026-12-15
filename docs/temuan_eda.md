\# Temuan EDA: Dataset CORD v2



\## Ukuran data

\- Train: 800 struk

\- Validation: 100 struk

\- Test: 100 struk

\- Tiap data punya 2 kolom: `image` (foto struk) dan `ground\_truth` (jawaban benar dalam format JSON)



\## Struktur label (target yang harus diekstrak)

\- `menu`: daftar item, tiap item berisi nama (`nm`), jumlah (`cnt`), dan harga (`price`)

\- `sub\_total`: subtotal, service, pajak

\- `total`: total pembayaran



\## Temuan penting

1\. Struk berasal dari restoran Indonesia (contoh: "Nasi Campur Bali"), jadi cocok untuk project ini.

2\. Format angka memakai koma sebagai pemisah ribuan (`1,591,600`), bukan titik. Parser angka harus bisa menangani kedua format.

3\. Label punya noise, misalnya `"40,000."` dengan titik di belakang. Parser harus membersihkannya.

4\. Nama item kadang terpotong (contoh: "Organic Green Sa"), karena memang begitu tercetak di struk.

5\. Satu struk bisa punya banyak item (contoh pertama punya 22 item), jadi ekstraksi item jauh lebih sulit daripada ekstraksi total.



\## Rencana

\- Fokus awal: ekstrak `total` (paling mudah diukur).

\- Tahap berikutnya: nama toko, tanggal, lalu daftar item.

