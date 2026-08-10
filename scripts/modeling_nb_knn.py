"""
modeling_nb_knn.py
--------------------
Tahap 2 (lanjutan): Split data, undersampling, ekstraksi fitur TF-IDF,
training model Naive Bayes & KNN, evaluasi, dan visualisasi.

Input  :
    data/anterin_clean_final.csv   (hasil dari gabung_dan_preprocessing.py)

Output :
    - Model evaluation report (dicetak ke layar)
    - Visualisasi disimpan ke results/:
      wordcloud_positif.png, wordcloud_negatif.png, distribusi_sentimen.png,
      perbandingan_model.png, hasil_perbandingan_model.csv

Cara pakai:
    pip install -r requirements.txt
    python scripts/modeling_nb_knn.py
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report
)
from imblearn.under_sampling import RandomUnderSampler

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

INPUT_CSV = DATA_DIR / "anterin_clean_final.csv"
RANDOM_STATE = 42
K_VALUES = [3, 5, 7]


def load_data():
    df = pd.read_csv(INPUT_CSV, sep=";", encoding="utf-8-sig")
    print(f"Total data dimuat: {len(df)}")
    print("Distribusi label:")
    print(df["label"].value_counts())
    return df


def split_data(df):
    X = df["clean_text"]
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y
    )
    print(f"\nData train: {len(X_train)} | Data test: {len(X_test)}")
    print("Distribusi label di data train sebelum undersampling:")
    print(y_train.value_counts())
    return X_train, X_test, y_train, y_test


def undersample_train(X_train, y_train):
    X_train_arr = X_train.values.reshape(-1, 1)

    rus = RandomUnderSampler(random_state=RANDOM_STATE)
    X_res, y_res = rus.fit_resample(X_train_arr, y_train)

    X_res = pd.Series(X_res.ravel())
    y_res = pd.Series(y_res)

    print("\nDistribusi label di data train SETELAH undersampling:")
    print(y_res.value_counts())
    return X_res, y_res


def ekstraksi_fitur(X_train, X_test):
    vectorizer = TfidfVectorizer()
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)
    print(f"\nJumlah fitur TF-IDF: {X_train_tfidf.shape[1]}")
    return X_train_tfidf, X_test_tfidf, vectorizer


def evaluasi_model(nama_model, y_test, y_pred, hasil_list):
    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred, average="weighted", zero_division=0)
    rec = recall_score(y_test, y_pred, average="weighted", zero_division=0)
    f1 = f1_score(y_test, y_pred, average="weighted", zero_division=0)

    print(f"\n=== {nama_model} ===")
    print(f"Accuracy  : {acc:.4f}")
    print(f"Precision : {prec:.4f}")
    print(f"Recall    : {rec:.4f}")
    print(f"F1-Score  : {f1:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, zero_division=0))

    cm = confusion_matrix(y_test, y_pred, labels=["positif", "negatif"])
    print("Confusion Matrix (baris=aktual, kolom=prediksi, urutan: positif, negatif):")
    print(cm)

    hasil_list.append({
        "model": nama_model, "accuracy": acc,
        "precision": prec, "recall": rec, "f1": f1
    })
    return cm


def buat_wordcloud(df):
    for label in ["positif", "negatif"]:
        teks = " ".join(df[df["label"] == label]["clean_text"])
        if not teks.strip():
            continue
        wc = WordCloud(width=800, height=400, background_color="white").generate(teks)
        plt.figure(figsize=(10, 5))
        plt.imshow(wc, interpolation="bilinear")
        plt.axis("off")
        plt.title(f"Wordcloud Ulasan {label.capitalize()}")
        plt.tight_layout()
        out_path = RESULTS_DIR / f"wordcloud_{label}.png"
        plt.savefig(out_path, dpi=150)
        plt.close()
        print(f"Wordcloud '{label}' disimpan: {out_path}")


def buat_grafik_distribusi(df):
    plt.figure(figsize=(6, 4))
    sns.countplot(data=df, x="label", order=["positif", "negatif"])
    plt.title("Distribusi Sentimen Data Final")
    plt.xlabel("Label")
    plt.ylabel("Jumlah")
    plt.tight_layout()
    out_path = RESULTS_DIR / "distribusi_sentimen.png"
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Grafik distribusi sentimen disimpan: {out_path}")


def buat_grafik_perbandingan(hasil_list):
    df_hasil = pd.DataFrame(hasil_list)
    df_melt = df_hasil.melt(id_vars="model", var_name="metrik", value_name="nilai")

    plt.figure(figsize=(10, 6))
    sns.barplot(data=df_melt, x="metrik", y="nilai", hue="model")
    plt.title("Perbandingan Performa Model (Naive Bayes vs KNN)")
    plt.ylim(0, 1)
    plt.ylabel("Skor")
    plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left")
    plt.tight_layout()
    out_path = RESULTS_DIR / "perbandingan_model.png"
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Grafik perbandingan model disimpan: {out_path}")

    print("\n=== RINGKASAN PERBANDINGAN MODEL ===")
    print(df_hasil.to_string(index=False))
    csv_out = RESULTS_DIR / "hasil_perbandingan_model.csv"
    df_hasil.to_csv(csv_out, index=False)


def main():
    df = load_data()

    # Visualisasi awal (pakai seluruh data, sebelum split)
    buat_grafik_distribusi(df)
    buat_wordcloud(df)

    # Split -> undersampling train -> TF-IDF
    X_train, X_test, y_train, y_test = split_data(df)
    X_train_res, y_train_res = undersample_train(X_train, y_train)
    X_train_tfidf, X_test_tfidf, vectorizer = ekstraksi_fitur(X_train_res, X_test)

    hasil_list = []

    # ---- Multinomial Naive Bayes ----
    nb = MultinomialNB()
    nb.fit(X_train_tfidf, y_train_res)
    y_pred_nb = nb.predict(X_test_tfidf)
    evaluasi_model("Naive Bayes", y_test, y_pred_nb, hasil_list)

    # ---- KNN dengan beberapa nilai K ----
    for k in K_VALUES:
        knn = KNeighborsClassifier(n_neighbors=k)
        knn.fit(X_train_tfidf, y_train_res)
        y_pred_knn = knn.predict(X_test_tfidf)
        evaluasi_model(f"KNN (K={k})", y_test, y_pred_knn, hasil_list)

    buat_grafik_perbandingan(hasil_list)

    print("\n=== SEMUA PROSES SELESAI ===")
    print("File yang dihasilkan di folder results/:")
    print("  - distribusi_sentimen.png")
    print("  - wordcloud_positif.png")
    print("  - wordcloud_negatif.png")
    print("  - perbandingan_model.png")
    print("  - hasil_perbandingan_model.csv")


if __name__ == "__main__":
    main()