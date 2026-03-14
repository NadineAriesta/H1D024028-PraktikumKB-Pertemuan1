# Program menentukan kategori umur

import random
import statistics

# Struktur data: list
data_umur = []

umur = int(input("Masukkan umur Anda: "))
data_umur.append(umur)

# Struktur kontrol
if umur <= 12:
    kategori = "Anak-anak"
elif umur <= 17:
    kategori = "Remaja"
elif umur <= 59:
    kategori = "Dewasa"
else:
    kategori = "Lansia"

print("Kategori umur Anda:", kategori)

# Menggunakan library statistics
jumlah_data = len(data_umur)
print("Jumlah data yang dimasukkan:", jumlah_data)

# Menggunakan library random
pesan = ["Tetap sehat!", "Semangat menjalani hari!", "Jaga kesehatan!"]
print("Pesan hari ini:", random.choice(pesan))
