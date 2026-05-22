# tests/test_extract.py

import pytest
import requests
from utils.extract import scrape_all_products

def test_scrape_all_products_success(requests_mock):
    # Buat mock HTML yang sesuai dengan struktur asli website
    mock_html = """
    <div class="collection-card">
        <div class="product-details">
            <h3 class="product-title">Test Shirt</h3>
            <div class="price-container"><span class="price">$25.00</span></div>
            <p>Rating: ⭐ 4.5 / 5</p>
            <p>3 Colors</p>
            <p>Size: M</p>
            <p>Gender: Men</p>
        </div>
    </div>
    """
    
    base_url = "https://fashion-studio.dicoding.dev"
    # Mock halaman 1
    requests_mock.get(base_url, text=mock_html)
    # Mock halaman 2
    requests_mock.get(f"{base_url}/page2", text=mock_html)
    # Mock halaman 3 akan kita buat kosong untuk mengetes kondisi berhenti
    requests_mock.get(f"{base_url}/page3", text="")

    # Panggil fungsi yang akan diuji
    result = scrape_all_products()
    
    # Harusnya hanya 2 produk yang ditemukan (dari page 1 dan 2)
    # karena kita set loop di fungsi aslinya berhenti jika tidak ada produk
    assert len(result) == 2
    assert result[0]['title'] == 'Test Shirt'
    assert result[0]['price'] == '$25.00'
    assert result[0]['rating'] == '4.5 / 5'


def test_scrape_network_error(requests_mock):
    # Simulasikan error jaringan
    base_url = "https://fashion-studio.dicoding.dev"
    requests_mock.get(base_url, exc=requests.exceptions.RequestException)
    
    result = scrape_all_products()
    
    # Hasilnya harus list kosong karena terjadi error dan loop berhenti
    assert result == []