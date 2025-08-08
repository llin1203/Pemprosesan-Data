from utils.extract import get_fashion_data
from utils.transform import transform_to_DataFrame, transform_data
from utils.load import (
    save_to_csv,
    save_to_google_sheets,
    store_to_postgre,
)


def main():
    # Extract
    raw_data = get_fashion_data()
    print("= Data Hasil Scraping =")
    df_raw = transform_to_DataFrame(raw_data)
    print(df_raw.head())
    print("Jumlah data hasil scrape:", len(raw_data))

    # Transform
    df_clean = transform_data(df_raw)
    print("\n== Data Setelah Transformasi ==")
    print(df_clean.head())
    print(f"Jumlah data setelah transformasi: {len(df_clean)}")

    # Tipe Data
    print("\n=== Tipe Data ===")
    df_clean.info()

    # Save ke CSV
    save_to_csv(df_clean, "fashion_db.csv")

    # Save ke Google Sheets
    save_to_google_sheets(
        df_clean,
        "1QD8ugRL7mWNf0G463X2jnEyaCPxFb24uoOF4lvMWfxM",
        "fashion_db",
        "google-sheets-api.json",
    )

    # Save ke PostgreSQL
    db_url = "postgresql://postgres:1412@localhost:5432/fashiondb"
    success = store_to_postgre(df_clean, db_url)
    if success:
        print("\nData berhasil disimpan ke database.")
    else:
        print("\nGagal menyimpan data ke database.")


if __name__ == "__main__":
    main()
