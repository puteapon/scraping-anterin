# 🛺 Analisis Sentimen Ulasan Aplikasi Anterin — Google Play Store

Repositori ini berisi keseluruhan kode program, dataset, proses *preprocessing*, serta hasil pemodelan dan evaluasi **Analisis Sentimen Ulasan Pengguna Aplikasi Anterin** menggunakan algoritma **Naive Bayes** dan **K-Nearest Neighbor (KNN)**.

---

## 📌 Informasi Penelitian

- **Judul Skripsi**: Perbandingan Algoritma Naive Bayes dan K-Nearest Neighbor (KNN) untuk Analisis Sentimen Ulasan Pengguna Aplikasi Anterin pada Google Play Store
- **Penulis**: Putri Amanda Teapon
- **NIM**: 12221924
- **Program Studi**: Informatika
- **Institusi**: STMIK El Rahma Yogyakarta
- **Tahun**: 2026

---

## 📂 Struktur Repositori

Repositori ini telah disusun secara modular dan terorganisir ke dalam subfolder khusus:

```text
scraping-anterin/
├── data/
│   ├── anterin_reviews_raw_v2.csv         # Dataset mentah hasil scraping (2.500 ulasan)
│   ├── anterin_rating3_to_label_v2.csv     # Ekstraksi ulasan rating 3 untuk labeling manual
│   ├── anterin_rating3_labeled_v2.csv      # Hasil labeling manual khusus ulasan rating 3
│   ├── kamus_normalisasi.csv              # Kamus pemetaan kata slang/tidak baku -> formal
│   └── anterin_clean_final.csv            # Dataset final setelah gabung label & preprocessing Sastrawi
├── scripts/
│   ├── scrape_anterin_v2.py               # Script 1: Scraping data dari Google Play Store
│   ├── extract_rating3_v2.py              # Script 2: Ekstraksi ulasan rating 3
│   ├── gabung_dan_preprocessing.py        # Script 3: Penggabungan label & Preprocessing Sastrawi
│   └── modeling_nb_knn.py                 # Script 4: Undersampling, TF-IDF, Model Training & Evaluasi
├── results/
│   ├── hasil_perbandingan_model.csv       # Tabel ringkasan skor akurasi, presisi, recall, & F1-Score
│   ├── distribusi_sentimen.png            # Grafik distribusi jumlah ulasan positif vs negatif
│   ├── wordcloud_positif.png              # Visualisasi kata yang paling sering muncul pada sentimen positif
│   ├── wordcloud_negatif.png              # Visualisasi kata yang paling sering muncul pada sentimen negatif
│   └── perbandingan_model.png             # Grafik batang perbandingan performa Naive Bayes vs KNN
├── requirements.txt                       # Daftar pustaka Python yang dibutuhkan
└── README.md                              # Dokumentasi resmi repositori ini
```

---

## ⚙️ Cara Menjalankan Project

### 1. Clone & Persiapan Environment

```bash
git clone https://github.com/puteapon/scraping-anterin.git
cd scraping-anterin
pip install -r requirements.txt
```

### 2. Tahap 1 — Web Scraping
Mengambil 2.500 ulasan terbaru dari Google Play Store (`com.anterin.dn`):
```bash
python scripts/scrape_anterin_v2.py
```

### 3. Tahap 2 — Labeling Rating 3
Ekstraksi rating 3 untuk dilabeli secara manual:
```bash
python scripts/extract_rating3_v2.py
```

### 4. Tahap 3 — Penggabungan Label & Preprocessing Teks
Menggabungkan label (Rating 4-5 = Positif, Rating 1-2 = Negatif, Rating 3 = Label Manual), dilanjutkan dengan *Cleaning*, *Case Folding*, *Normalisasi Slang*, *Stopword Removal*, dan *Stemming* (Sastrawi):
```bash
python scripts/gabung_dan_preprocessing.py
```

### 5. Tahap 4 — Pemodelan & Evaluasi (Naive Bayes vs KNN)
Melakukan pembagian data (*Train-Test Split* 80:20), *Random Undersampling* pada data latih, Ekstraksi Fitur *TF-IDF*, pelatihan model Naive Bayes & KNN ($K=3, 5, 7$), serta membuat grafik visualisasi:
```bash
python scripts/modeling_nb_knn.py
```

---

## 📊 Hasil Evaluasi & Visualisasi Penelitian

### 📈 1. Perbandingan Performa Model

| Model | Accuracy | Precision | Recall | F1-Score |
|---|:---:|:---:|:---:|:---:|
| **Multinomial Naive Bayes** | **0.8659** | **0.8712** | **0.8659** | **0.8665** |
| **KNN (K=3)** | 0.7712 | 0.8105 | 0.7712 | 0.7758 |
| **KNN (K=5)** | 0.7762 | 0.8123 | 0.7762 | 0.7806 |
| **KNN (K=7)** | 0.7912 | 0.8197 | 0.7912 | 0.7947 |

> **Kesimpulan**: Algoritma **Multinomial Naive Bayes** menghasilkan performa tertinggi dengan **Akurasi 86.59%** dan **F1-Score 86.65%**, unggul dibandingkan algoritma **K-Nearest Neighbor (KNN)** pada seluruh variasi nilai $K$.

---

### 🎨 2. Visualisasi Grafik & Wordcloud

#### A. Perbandingan Performa Model (NB vs KNN)
![Perbandingan Model](results/perbandingan_model.png)

#### B. Distribusi Sentimen Dataset Final
![Distribusi Sentimen](results/distribusi_sentimen.png)

#### C. Wordcloud Sentimen Positif & Negatif
| Wordcloud Ulasan Positif | Wordcloud Ulasan Negatif |
|:---:|:---:|
| ![Wordcloud Positif](results/wordcloud_positif.png) | ![Wordcloud Negatif](results/wordcloud_negatif.png) |

---

## 📄 Lisensi & Hak Cipta

Repositori ini dibuat untuk keperluan akademik (Tugas Akhir/Skripsi di **STMIK El Rahma Yogyakarta**). Kode dan dataset disediakan secara terbuka untuk mendukung transparansi dan reproduksibilitas ilmiah.

---
*STMIK El Rahma Yogyakarta — 2026*
