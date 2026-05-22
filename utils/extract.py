# utils/extract.py

import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

def scrape_all_products():
    """
    Fungsi untuk mengekstrak data produk dari seluruh halaman website
    dengan selector dan struktur URL yang sudah diperbaiki.
    """
    # 1. PERBAIKAN STRUKTUR URL
    # Halaman 1 adalah base URL, halaman berikutnya menggunakan format /page{nomor}
    base_url = "https://fashion-studio.dicoding.dev"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    all_products = []
    extraction_timestamp = datetime.now()

    for page in range(1, 51): # Loop dari halaman 1 sampai 50
        # Sesuaikan URL untuk halaman pertama dan halaman berikutnya
        url = f"{base_url}/page{page}" if page > 1 else base_url
        
        try:
            print(f"Scraping page {page}: {url}")
            response = requests.get(url, headers=headers, timeout=15)
            response.raise_for_status() 
        except requests.exceptions.RequestException as e:
            print(f"Error fetching page {page}: {e}. Stopping.")
            break # Hentikan jika ada error, misal halaman tidak ditemukan

        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 2. PERBAIKAN SELECTOR UTAMA
        # Container utamanya adalah 'div.collection-grid' dan cardnya adalah 'div.collection-card'
        product_cards = soup.find_all('div', class_='collection-card')
        
        if not product_cards:
            print(f"No products found on page {page}. Stopping scrape.")
            break

        for card in product_cards:
            try:
                # Mengambil detail dari dalam card
                details_container = card.find('div', class_='product-details')
                if not details_container:
                    continue

                # 3. PERBAIKAN SEMUA SELECTOR DETAIL PRODUK
                title = details_container.find('h3', class_='product-title').text.strip()
                
                # Harga memiliki struktur berbeda, coba cari span di dalam price-container dulu
                price_span = details_container.find('span', class_='price')
                if price_span:
                    price = price_span.text.strip()
                else:
                    price = "Price Unavailable" # Handle jika harga tidak ada

                # Untuk sisa detail, kita cari semua <p> dan identifikasi dari teksnya
                paragraphs = details_container.find_all('p')
                rating = "Not Rated"
                colors = "N/A"
                size = "N/A"
                gender = "N/A"

                for p in paragraphs:
                    text = p.text.strip()
                    if "Rating:" in text:
                        rating = text.replace("Rating: ⭐ ", "").strip()
                    elif "Colors" in text:
                        colors = text
                    elif "Size:" in text:
                        size = text
                    elif "Gender:" in text:
                        gender = text

                all_products.append({
                    "title": title,
                    "price": price,
                    "rating": rating,
                    "colors": colors,
                    "size": size,
                    "gender": gender,
                    "timestamp": extraction_timestamp
                })

            except AttributeError as e:
                # Jika ada error saat memproses sebuah card, lewati saja
                print(f"Skipping a product card on page {page} due to parsing error: {e}")
                continue
                
    print(f"Extraction complete. Total products found: {len(all_products)}")
    return all_products