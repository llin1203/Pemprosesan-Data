import pandas as pd
from datetime import datetime
import re


def transform_to_DataFrame(data):
    return pd.DataFrame(data)


def transform_data(data, exchange_rate=16000):
    df = pd.DataFrame(data).copy()

    # Cleaning Data
    def clean_title(val):
        return val.strip() if isinstance(val, str) else "unknown product"

    def clean_price(val):
        return val.strip() if isinstance(val, str) else "$0.00"

    def clean_rating_text(val):
        if not isinstance(val, str):
            return "0.0"
        match = re.search(r"[\d.]+", val)
        return match.group() if match else "0.0"

    def clean_colors_text(val):
        if not isinstance(val, str):
            return "0"
        match = re.search(r"\d+", val)
        return match.group() if match else "0"

    def clean_size(val):
        if not isinstance(val, str):
            return ""
        return val.replace("Size:", "").strip()

    def clean_gender(val):
        if not isinstance(val, str):
            return ""
        return val.replace("Gender:", "").strip()

    df["title"] = df["title"].apply(clean_title)
    df["price"] = df["price"].apply(clean_price)
    df["rating"] = df["rating"].apply(clean_rating_text)
    df["colors"] = df["colors"].apply(clean_colors_text)
    df["size"] = df["size"].apply(clean_size)
    df["gender"] = df["gender"].apply(clean_gender)

    # Drop-Na
    df = df.dropna(subset=["title", "price", "rating", "colors", "size", "gender"])

    # Drop-Unknown product
    df = df[df["title"].str.strip().str.lower() != "unknown product"]
    df = df[df["title"].str.strip() != ""]

    # Filter price
    df = df[df["price"].str.contains(r"\$") & df["price"].str.contains(r"\d")]

    # Konversi price ke float
    df["price_in_dollar"] = pd.to_numeric(
        df["price"].str.replace("$", "", regex=False).str.replace(",", "", regex=False),
        errors="coerce",
    )
    df = df.dropna(subset=["price_in_dollar"])

    # Konversi dolar ke rupiah
    df["price"] = (df["price_in_dollar"] * exchange_rate).astype(float)
    df = df.drop(columns=["price_in_dollar"])
    # price >0
    df = df[(df["price"] > 0)]

    # Bersihkan rating ke float
    def clean_rating(r):
        try:
            return float(str(r).split()[0])
        except (ValueError, AttributeError):
            return None

    df["rating"] = df["rating"].apply(clean_rating)
    df = df.dropna(subset=["rating"])

    # Ekstrak angka dari colors
    df["colors"] = pd.to_numeric(df["colors"], errors="coerce").astype("Int64")

    # Tipe objek (object)
    df["size"] = df["size"].astype("object")
    df["gender"] = df["gender"].astype("object")
    df["title"] = df["title"].astype("object")

    # Urut Kolom + Timestamp
    df = df[["title", "price", "rating", "colors", "size", "gender"]]
    df["timestamp"] = datetime.now()

    # Drop Duplicates
    df = df.drop_duplicates()

    return df
