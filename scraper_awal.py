import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops"
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# DEBUG: Kita cek dulu, Python nemu kotak produknya nggak?
items = soup.find_all('div', class_='thumbnail')
print(f"Jumlah item yang ditemukan: {len(items)}") 

semua_data = []

# for product in items:
#     # Pakai .get_text(strip=True) biar lebih bersih narik teksnya
#     nama_tag = product.find('a', class_='title')
#     harga_tag = product.find('h4', class_='price')
    
#     # Cek apakah tag-nya ketemu sebelum diambil teksnya
#     if nama_tag and harga_tag:
#         nama = nama_tag.get_text(strip=True)
#         harga = harga_tag.get_text(strip=True)
        
#         semua_data.append({
#             'Nama Produk': nama,
#             'Harga': harga
#         })
for product in items:
    nama = product.find('a', class_='title').get_text(strip=True)
    harga_raw = product.find('h4', class_='price').get_text(strip=True)
    
    # --- PROSES PEMBERSIHAN (DATA CLEANING) ---
    # Buang tanda '$' dan ubah jadi angka desimal
    harga_bersih = harga_raw.replace('$', '').strip()
    harga_angka = float(harga_bersih)
    
    semua_data.append({
        'Nama Produk': nama,
        'Harga Original': harga_raw, # Tetap simpan aslinya buat cadangan
        'Harga Angka': harga_angka  # Ini yang bakal disukai klien
    })        

# Cek sebelum simpan
if len(semua_data) > 0:
    df = pd.DataFrame(semua_data)
    df.to_csv('hasil_scraping.csv', index=False)
    print("Selesai! File 'hasil_scraping.csv' harusnya udah isi sekarang.")
else:
    print("Aduh Ji, list 'semua_data' masih kosong nih. Ada yang salah sama filternya.")