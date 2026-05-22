# utils/load.py
import pandas as pd
import gspread
from gspread_dataframe import set_with_dataframe
from sqlalchemy import create_engine

# --- FUNGSI 1: LOAD KE CSV ---
def load_to_csv(df, filename):
    try:
        df.to_csv(filename, index=False)
        print(f"Data successfully loaded to {filename}")
    except IOError as e:
        print(f"Error saving data to CSV: {e}")

# --- FUNGSI 2: LOAD KE GOOGLE SHEETS ---
def load_to_gsheets(df, sheet_key, service_account_file):
    try:
        gc = gspread.service_account(filename=service_account_file)
        spreadsheet = gc.open_by_key(sheet_key)
        worksheet = spreadsheet.worksheet("Sheet1") # Atau nama worksheet lain
        
        # Hapus data lama dan tulis data baru
        worksheet.clear()
        set_with_dataframe(worksheet, df)
        print("Data successfully loaded to Google Sheets.")
    except gspread.exceptions.SpreadsheetNotFound:
        print(f"Error: Spreadsheet with key '{sheet_key}' not found.")
    except Exception as e:
        print(f"An error occurred while loading to Google Sheets: {e}")

# --- FUNGSI 3: LOAD KE POSTGRESQL ---
def load_to_postgres(df, db_connection_str, table_name):
    try:
        engine = create_engine(db_connection_str)
        df.to_sql(table_name, engine, if_exists='replace', index=False)
        print(f"Data successfully loaded to PostgreSQL table '{table_name}'.")
    except Exception as e:
        print(f"An error occurred while loading to PostgreSQL: {e}")