# 🛺 Scraping Data Ulasan Anterin — Google Play Store

Repositori ini berisi kode program, dataset hasil pengambilan data, serta dokumentasi proses **web scraping** ulasan pengguna aplikasi **Anterin** dari Google Play Store, sebagai bagian dari penelitian skripsi berikut.

## 📌 Informasi Penelitian

- **Judul**: Perbandingan Algoritma Naive Bayes dan K-Nearest Neighbor (KNN) untuk Analisis Sentimen Ulasan Pengguna Aplikasi Anterin pada Google Play Store
- **Penulis**: Putri Amanda Teapon
- **NIM**: 12221924
- **Program Studi**: Informatika
- **Institusi**: STMIK El Rahma Yogyakarta

## 🎯 Tujuan Repositori

Repositori ini dipisahkan secara khusus dari repositori utama proses pemodelan, dengan tujuan:

1. Mendukung **reproduksibilitas penelitian**, sehingga tahapan pengambilan data (*web scraping*) dapat ditelusuri dan dijalankan ulang secara independen oleh pihak lain (dosen pembimbing, penguji, maupun peneliti lain).
2. Mendokumentasikan secara transparan **bagaimana** data ulasan aplikasi Anterin dikumpulkan — mulai dari sumber data, jumlah data, hingga atribut yang diambil.
3. Menyediakan **dataset mentah** hasil scraping sebagai bukti keaslian dan sumber data penelitian.

## 📂 Struktur Repositori

```
scraping-anterin/
├── scrape_anterin_v2.py         # Script utama untuk melakukan scraping ulasan
├── anterin_reviews_raw_v2.csv   # Dataset mentah hasil scraping (2.500 ulasan)
├── requirements.txt             # Daftar pustaka Python yang dibutuhkan
└── README.md                    # Dokumentasi repositori (file ini)
```

## 🔍 Tentang Proses Scraping

Data diambil langsung dari halaman ulasan aplikasi Anterin di Google Play Store menggunakan *package ID* `com.anterin.dn`. Proses ini memanfaatkan pustaka Python pihak ketiga untuk mengakses data ulasan publik yang tersedia di platform tersebut, tanpa memerlukan autentikasi khusus.

| Detail | Keterangan |
|---|---|
| Sumber data | Google Play Store |
| Package ID aplikasi | `com.anterin.dn` |
| Bahasa pemrograman | Python 3.14.6 |
| Jumlah data yang diambil | 2.500 ulasan mentah |
| Atribut data | ID ulasan, nama pengguna, teks ulasan, rating (1–5), jumlah *thumbs up*, versi aplikasi, tanggal ulasan |
| Format output | CSV (delimiter `;`) |

## ⚙️ Cara Menjalankan

1. Clone repositori ini:
   ```bash
   git clone https://github.com/puteapon/scraping-anterin.git
   cd scraping-anterin
   ```
2. Install dependensi yang dibutuhkan:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan script scraping:
   ```bash
   python scrape_anterin_v2.py
   ```
4. Hasil scraping akan tersimpan sebagai `anterin_reviews_raw_v2.csv`.

## 📊 Tahap Selanjutnya

Dataset hasil scraping pada repositori ini digunakan sebagai input untuk tahap pelabelan, *preprocessing*, dan pemodelan (Naive Bayes & K-Nearest Neighbor) pada repositori/notebook utama penelitian.

## 📄 Lisensi & Penggunaan

Repositori ini dibuat untuk keperluan akademik (Tugas Akhir/Skripsi). Data ulasan yang dikumpulkan bersumber dari ulasan publik pengguna di Google Play Store dan digunakan semata-mata untuk kepentingan penelitian ilmiah.

---
*STMIK El Rahma Yogyakarta — 2026*
