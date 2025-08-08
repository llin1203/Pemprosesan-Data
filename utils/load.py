from sqlalchemy import create_engine
import gspread
from google.oauth2.service_account import Credentials


def save_to_csv(df, filepath="data.csv"):
    df.to_csv(filepath, index=False)


def save_to_google_sheets(df, spreadsheet_id, worksheet_name, creds_json_path):
    for col in df.select_dtypes(
        include=["datetime64[ns]", "datetime64[ns, UTC]"]
    ).columns:
        df[col] = df[col].astype(str)

    scopes = ["https://www.googleapis.com/auth/spreadsheets"]
    creds = Credentials.from_service_account_file(creds_json_path, scopes=scopes)
    client = gspread.authorize(creds)

    sheet = client.open_by_key(spreadsheet_id)
    try:
        worksheet = sheet.worksheet(worksheet_name)
    except gspread.WorksheetNotFound:
        worksheet = sheet.add_worksheet(
            title=worksheet_name, rows=str(len(df) + 1), cols=str(len(df.columns))
        )

    worksheet.update([df.columns.values.tolist()] + df.values.tolist())


def store_to_postgre(data, db_url):
    try:
        engine = create_engine(db_url)
        with engine.connect() as con:
            data.to_sql("fashion_products", con=con, if_exists="append", index=False)
            return True
    except Exception as e:
        print(f"Terjadi kesalahan saat menyimpan data: {e}")
        return False
