# utils/transform.py

import pandas as pd

def transform_data(data):
    if not data:
        return pd.DataFrame()

    df = pd.DataFrame(data)

    # 1. Hapus baris dengan data tidak valid
    df = df[~df['title'].str.contains("Unknown Product", na=False)]
    df = df[~df['rating'].str.contains("Invalid Rating|Not Rated", na=False)]

    # 2. Transformasi dan Konversi Tipe Data
    def convert_price(price_str):
        try:
            # Hapus pembulatan ke integer, biarkan dalam bentuk float
            return float(str(price_str).replace('$', '').strip()) * 16000.0 # <-- UBAH INI
        except (ValueError, AttributeError):
            return None
    df['price'] = df['price'].apply(convert_price)

    def convert_rating(rating_str):
        try:
            return float(str(rating_str).split('/')[0].strip())
        except (ValueError, IndexError):
            return None
    df['rating'] = df['rating'].apply(convert_rating)

    def convert_colors(colors_str):
        try:
            return int(str(colors_str).split(' ')[0].strip())
        except (ValueError, IndexError):
            return None
    df['colors'] = df['colors'].apply(convert_colors)
    
    df['size'] = df['size'].str.replace('Size: ', '').str.strip()
    df['gender'] = df['gender'].str.replace('Gender: ', '').str.strip()
    
    # 3. Handle Nulls and Duplicates (SETELAH DATA BERSIH)
    df.dropna(inplace=True)
    df.drop_duplicates(inplace=True)

    # 4. Final Type Casting
    if not df.empty:
        df = df.astype({
            'price': 'float64', # <-- UBAH INI
            'rating': 'float64', 
            'colors': 'int64',
            'timestamp': 'datetime64[ns]'
        })

    return df