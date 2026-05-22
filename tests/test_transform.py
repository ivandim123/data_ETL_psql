# tests/test_transform.py

import pandas as pd
from utils.transform import transform_data
from datetime import datetime

def test_transform_data_success():
    ts = datetime.now()
    raw_data = [
        {'title': 'Cool T-Shirt', 'price': '$20.00', 'rating': '4.5 / 5', 'colors': '3 Colors', 'size': 'Size: L', 'gender': 'Gender: Men', 'timestamp': ts},
        {'title': 'Cool T-Shirt', 'price': '$20.00', 'rating': '4.5 / 5', 'colors': '3 Colors', 'size': 'Size: L', 'gender': 'Gender: Men', 'timestamp': ts},
        {'title': 'Bad Data', 'price': 'Free', 'rating': 'N/A', 'colors': 'Unknown', 'size': '?', 'gender': '?', 'timestamp': ts}
    ]
    df = transform_data(raw_data)
    
    # Periksa hasil dan tipe data yang benar
    assert len(df) == 1
    assert df.iloc[0]['price'] == 320000.0 # <-- UBAH INI (menjadi float)
    assert df['price'].dtype == 'float64' # <-- TAMBAHKAN INI (cek tipe data)

def test_transform_empty_data():
    df = transform_data([])
    assert df.empty