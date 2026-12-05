
import requests

url = "http://127.0.0.1:5000/mahasiswa"


# =====================================
# METHOD GET
# Mengambil data mahasiswa
# =====================================

print("\n========== METHOD GET ==========")

response = requests.get(url)

print("Status Code:", response.status_code)
print("Data:", response.json())


# =====================================
# METHOD POST
# Menambahkan mahasiswa
# =====================================

print("\n========== METHOD POST ==========")

data_baru = {
    "nama": "Citra",
    "jurusan": "Teknik Informatika"
}

response = requests.post(url, json=data_baru)

print("Status Code:", response.status_code)
print("Hasil:", response.json())


# =====================================
# METHOD PUT
# Mengubah data mahasiswa ID 3
# =====================================

print("\n========== METHOD PUT ==========")

data_update = {
    "nama": "Citra Amelia",
    "jurusan": "Sistem Informasi"
}

response = requests.put(url + "/3", json=data_update)

print("Status Code:", response.status_code)
print("Hasil:", response.json())


# =====================================
# METHOD DELETE
# Menghapus mahasiswa ID 3
# =====================================

print("\n========== METHOD DELETE ==========")

response = requests.delete(url + "/3")

print("Status Code:", response.status_code)
print("Hasil:", response.json())


# =====================================
# GET DATA TERBARU
# =====================================

print("\n========== DATA TERBARU ==========")

response = requests.get(url)

print("Status Code:", response.status_code)
print("Data:", response.json())
