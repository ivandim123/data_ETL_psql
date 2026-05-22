# tests/test_load.py

import pandas as pd
from unittest.mock import patch, MagicMock
from utils.load import load_to_csv, load_to_gsheets, load_to_postgres

# Tes ini sudah benar dan tidak perlu diubah
@patch('pandas.DataFrame.to_csv')
def test_load_to_csv(mock_to_csv):
    df = pd.DataFrame({'col': [1]})
    load_to_csv(df, 'test.csv')
    mock_to_csv.assert_called_once_with('test.csv', index=False)

# --- PERBAIKI TES INI ---
@patch('utils.load.set_with_dataframe') # Patch di tempat fungsi digunakan
@patch('utils.load.gspread.service_account') # Patch di tempat fungsi digunakan
def test_load_to_gsheets(mock_service_account, mock_set_df):
    df = pd.DataFrame({'col': [1]})
    
    # Buat mock yang lebih lengkap
    mock_worksheet = MagicMock()
    mock_spreadsheet = MagicMock()
    mock_spreadsheet.worksheet.return_value = mock_worksheet
    mock_service_account.return_value.open_by_key.return_value = mock_spreadsheet
    
    load_to_gsheets(df, 'fake_key', 'fake_file.json')
    
    mock_service_account.assert_called_once_with(filename='fake_file.json')
    mock_service_account.return_value.open_by_key.assert_called_once_with('fake_key')
    mock_spreadsheet.worksheet.assert_called_once_with("Sheet1")
    mock_worksheet.clear.assert_called_once()
    mock_set_df.assert_called_once_with(mock_worksheet, df)

# --- PERBAIKI TES INI ---
@patch('pandas.DataFrame.to_sql')
@patch('utils.load.create_engine') # Patch di tempat fungsi digunakan
def test_load_to_postgres(mock_create_engine, mock_to_sql):
    df = pd.DataFrame({'col': [1]})
    mock_engine = MagicMock()
    mock_create_engine.return_value = mock_engine
    
    load_to_postgres(df, 'fake_conn_str', 'fake_table')

    mock_create_engine.assert_called_once_with('fake_conn_str')
    mock_to_sql.assert_called_once_with('fake_table', mock_engine, if_exists='replace', index=False)