"""
gabung_dan_preprocessing.py
-----------------------------
Tahap 1: Menggabungkan label dari 3 sumber rating menjadi satu dataset final,
lalu melakukan preprocessing teks lengkap.

Aturan penggabungan label:
- Rating 4-5  -> positif (otomatis)
- Rating 1-2  -> negatif (otomatis)
- Rating 3    -> sesuai manual_label (yang "buang" DIHAPUS dari dataset)

Tahap preprocessing:
1. Cleaning       (hapus URL, mention, angka, tanda baca, karakter berulang)
2. Case folding   (huruf kecil semua)
3. Normalisasi    (kata tidak baku -> baku, pakai kamus_normalisasi.csv)
4. Stopword removal (Sastrawi)
5. Stemming       (Sastrawi)

Input  :
    data/anterin_reviews_raw_v2.csv         (semua data hasil scraping, sep=;)
    data/anterin_rating3_labeled_v2.csv     (hasil labeling manual rating 3, sep=;)
    data/kamus_normalisasi.csv              (kamus kata tidak baku -> baku, sep=;)

Output :
    data/anterin_clean_final.csv
    (kolom: reviewId, review_text, clean_text, label)

Cara pakai:
    pip install -r requirements.txt
    python scripts/gabung_dan_preprocessing.py
"""

import re
from pathlib import Path
import pandas as pd
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

RAW_CSV = DATA_DIR / "anterin_reviews_raw_v2.csv"
RATING3_LABELED_CSV = DATA_DIR / "anterin_rating3_labeled_v2.csv"
KAMUS_CSV = DATA_DIR / "kamus_normalisasi.csv"
OUTPUT_CSV = DATA_DIR / "anterin_clean_final.csv"


# ======================================================
# TAHAP 1: PENGGABUNGAN LABEL
# ======================================================
def gabungkan_label():
    df = pd.read_csv(RAW_CSV, sep=";", encoding="utf-8-sig")
    df_r3 = pd.read_csv(RATING3_LABELED_CSV, sep=";", encoding="utf-8-sig")

    print(f"Total data mentah          : {len(df)}")
    print(f"Total data rating 3 (label): {len(df_r3)}")

    # Buat mapping reviewId -> manual_label untuk rating 3
    label_map = dict(zip(df_r3["reviewId"], df_r3["manual_label"]))

    def tentukan_label(row):
        if row["rating"] in [4, 5]:
            return "positif"
        elif row["rating"] in [1, 2]:
            return "negatif"
        elif row["rating"] == 3:
            return label_map.get(row["reviewId"], "buang")  # default buang kalau tidak ketemu
        return "buang"

    df["label"] = df.apply(tentukan_label, axis=1)

    # Hapus data yang labelnya "buang"
    sebelum = len(df)
    df = df[df["label"] != "buang"].copy()
    sesudah = len(df)
    print(f"\nData dibuang (label 'buang'): {sebelum - sesudah}")
    print(f"Total data final setelah gabungan: {sesudah}")

    print("\nDistribusi label akhir:")
    print(df["label"].value_counts())

    return df


# ======================================================
# TAHAP 2: PREPROCESSING TEKS
# ======================================================
def load_kamus_normalisasi():
    kamus_df = pd.read_csv(KAMUS_CSV, sep=";", encoding="utf-8-sig")
    return dict(zip(kamus_df["slang"], kamus_df["formal"]))


def cleaning(text):
    text = str(text)
    text = re.sub(r"http\S+|www\S+", " ", text)          # hapus URL
    text = re.sub(r"@\w+|#\w+", " ", text)                # hapus mention/hashtag
    text = re.sub(r"[^a-zA-Z\s]", " ", text)               # hapus angka & tanda baca
    text = re.sub(r"(.)\1{2,}", r"\1\1", text)             # kurangi huruf berulang (misal "bagussss" -> "baguss")
    text = re.sub(r"\s+", " ", text).strip()               # rapikan spasi berlebih
    return text


def case_folding(text):
    return text.lower()


def normalisasi(text, kamus):
    tokens = text.split()
    hasil = [kamus.get(t, t) for t in tokens]
    return " ".join(hasil)


def main():
    print("=== TAHAP 1: PENGGABUNGAN LABEL ===\n")
    df = gabungkan_label()

    print("\n=== TAHAP 2: PREPROCESSING TEKS ===\n")
    kamus = load_kamus_normalisasi()
    print(f"Kamus normalisasi dimuat: {len(kamus)} kata")

    stopword_factory = StopWordRemoverFactory()
    stopword_remover = stopword_factory.create_stop_word_remover()

    stemmer_factory = StemmerFactory()
    stemmer = stemmer_factory.create_stemmer()

    hasil_clean = []
    total = len(df)
    for i, text in enumerate(df["review_text"], 1):
        t = cleaning(text)
        t = case_folding(t)
        t = normalisasi(t, kamus)
        t = stopword_remover.remove(t)
        t = stemmer.stem(t)
        hasil_clean.append(t)

        if i % 100 == 0 or i == total:
            print(f"Preprocessing: {i}/{total}")

    df["clean_text"] = hasil_clean

    # Hapus baris yang clean_text-nya jadi kosong setelah preprocessing
    sebelum = len(df)
    df = df[df["clean_text"].str.strip() != ""].copy()
    sesudah = len(df)
    if sebelum != sesudah:
        print(f"\nBaris dihapus karena clean_text kosong: {sebelum - sesudah}")

    df_final = df[["reviewId", "review_text", "clean_text", "label"]].copy()
    df_final.to_csv(OUTPUT_CSV, index=False, sep=";", encoding="utf-8-sig")

    print(f"\n=== SELESAI ===")
    print(f"Total data final: {len(df_final)}")
    print(f"File tersimpan: {OUTPUT_CSV}")
    print("\nDistribusi label final:")
    print(df_final["label"].value_counts())
    print("\nContoh hasil preprocessing:")
    print(df_final[["review_text", "clean_text"]].head(5).to_string())


if __name__ == "__main__":
    main()