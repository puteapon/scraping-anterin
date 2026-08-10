"""
Scraping ulasan aplikasi Anterin dari Google Play Store.

Package ID  : com.anterin.dn
Library     : google-play-scraper
Output      : data/anterin_reviews_raw_v2.csv

Cara pakai:
    pip install -r requirements.txt
    python scripts/scrape_anterin_v2.py
"""

import time
from pathlib import Path
import pandas as pd
from google_play_scraper import reviews, Sort

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

APP_ID = "com.anterin.dn"
LANG = "id"
COUNTRY = "id"
TARGET_COUNT = 2500
BATCH_SIZE = 200          # jumlah ulasan per request (max 200 disarankan lib)
OUTPUT_CSV = DATA_DIR / "anterin_reviews_raw_v2.csv"


def scrape_reviews(app_id, target_count):
    all_reviews = []
    continuation_token = None

    while len(all_reviews) < target_count:
        result, continuation_token = reviews(
            app_id,
            lang=LANG,
            country=COUNTRY,
            sort=Sort.NEWEST,
            count=BATCH_SIZE,
            continuation_token=continuation_token,
        )

        if not result:
            print("Tidak ada ulasan baru, scraping dihentikan lebih awal.")
            break

        all_reviews.extend(result)
        print(f"Terkumpul: {len(all_reviews)} ulasan")

        # jeda untuk menghindari rate limit
        time.sleep(1)

        if continuation_token is None:
            print("Sudah mencapai ulasan paling lama yang tersedia.")
            break

    return all_reviews[:target_count]


def main():
    print(f"Mulai scraping ulasan untuk app_id: {APP_ID}")
    raw_reviews = scrape_reviews(APP_ID, TARGET_COUNT)

    df = pd.DataFrame(raw_reviews)

    # ambil kolom yang relevan saja
    keep_cols = ["reviewId", "userName", "content", "score",
                 "thumbsUpCount", "reviewCreatedVersion", "at"]
    keep_cols = [c for c in keep_cols if c in df.columns]
    df = df[keep_cols]

    df.rename(columns={
        "content": "review_text",
        "score": "rating",
        "at": "review_date",
    }, inplace=True)

    df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8-sig", sep=";")
    print(f"\nSelesai. {len(df)} ulasan disimpan ke {OUTPUT_CSV}")
    print("\nDistribusi rating:")
    print(df["rating"].value_counts().sort_index())


if __name__ == "__main__":
    main()