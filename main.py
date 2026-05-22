# main.py
from utils.extract import scrape_all_products
from utils.transform import transform_data
from utils.load import load_to_csv, load_to_gsheets, load_to_postgres

def main():
    # --- Masukkan kredensial dan konfigurasi Anda di sini ---
    GSHEETS_SHEET_KEY = "1DueB6zqzC-H1jFeaZ7PPnGaPb1dDztQwaEhV6q5sXSc" # Ganti dengan key Anda
    GSHEETS_SERVICE_ACCOUNT = "google-sheets-api.json"
    POSTGRES_CONN_STR = "postgresql://ivandim:mypassword@localhost:5432/fashion_db" # Ganti
    POSTGRES_TABLE_NAME = "fashion_products"
    CSV_FILENAME = "products.csv"
    
    # 1. Extract
    print("Starting extraction...")
    raw_data = scrape_all_products()
    print("Extraction complete.")

    # 2. Transform
    print("Starting transformation...")
    clean_df = transform_data(raw_data)
    if clean_df.empty:
        print("No data to load. Exiting.")
        return
    print("Transformation complete.")
    
    # 3. Load
    print("Starting loading process...")
    load_to_csv(clean_df, CSV_FILENAME)
    load_to_gsheets(clean_df, GSHEETS_SHEET_KEY, GSHEETS_SERVICE_ACCOUNT)
    load_to_postgres(clean_df, POSTGRES_CONN_STR, POSTGRES_TABLE_NAME)
    print("ETL Pipeline finished successfully.")

if __name__ == "__main__":
    main()