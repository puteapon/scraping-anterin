"""
Memisahkan ulasan rating 3 dari data hasil scraping v2 (data/anterin_reviews_raw_v2.csv)
untuk kemudian dilabeli manual.

Input   : data/anterin_reviews_raw_v2.csv   (delimiter ;)
Output  : data/anterin_rating3_to_label_v2.csv   (delimiter ;)

Cara pakai:
    pip install -r requirements.txt
    python scripts/extract_rating3_v2.py
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

INPUT_CSV = DATA_DIR / "anterin_reviews_raw_v2.csv"
OUTPUT_CSV = DATA_DIR / "anterin_rating3_to_label_v2.csv"


def main():
    df = pd.read_csv(INPUT_CSV, sep=";", encoding="utf-8-sig")

    print(f"Total data dibaca: {len(df)}")
    print("\nDistribusi rating:")
    print(df["rating"].value_counts().sort_index())

    # Filter hanya rating 3
    df_r3 = df[df["rating"] == 3].copy()
    print(f"\nTotal ulasan rating 3: {len(df_r3)}")

    # Ambil kolom yang dibutuhkan untuk proses labeling manual
    df_r3 = df_r3[["reviewId", "review_text", "rating"]].copy()

    # Siapkan kolom kosong untuk diisi manual (positif / negatif / buang)
    df_r3["manual_label"] = ""

    df_r3.to_csv(OUTPUT_CSV, index=False, sep=";", encoding="utf-8-sig")

    print(f"\nSelesai. File tersimpan: {OUTPUT_CSV}")
    print("Kolom: reviewId, review_text, manual_label (kosong, siap diisi)")


if __name__ == "__main__":
    main()