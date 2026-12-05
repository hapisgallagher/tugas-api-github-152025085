# Praktikum API, Git, dan GitHub
NAMA : Hafizh Yusran Fadhilah
NRP : 152025085

## Deskripsi Project

Project ini dibuat untuk memenuhi tugas praktikum yang membahas penggunaan API, Python, Git, dan GitHub.

Program ini memiliki dua bagian utama, yaitu **GitHub Profile Viewer** dan **REST API Mahasiswa**. GitHub Profile Viewer digunakan untuk mengambil informasi profil dan daftar repository pengguna GitHub. Sementara itu, REST API Mahasiswa digunakan untuk mengelola data mahasiswa menggunakan metode GET, POST, PUT, dan DELETE.

## Tujuan

1. Memahami cara menggunakan API dengan Python.
2. Mengambil data dari GitHub API menggunakan library Requests.
3. Membuat REST API sederhana menggunakan Flask.
4. Memahami penggunaan metode GET, POST, PUT, dan DELETE.
5. Mengolah dan menampilkan data dalam format JSON.
6. Memahami penggunaan Git dan GitHub untuk mengelola project.

## Fitur Program

### 1. GitHub Profile Viewer

Fitur ini digunakan untuk mencari informasi pengguna GitHub berdasarkan username.

Informasi yang ditampilkan meliputi:
- Username GitHub.
- Nama pengguna.
- Jumlah repository publik.
- Jumlah followers.
- Jumlah following.
- Tanggal pembuatan akun.
- Lima repository pertama beserta bahasa pemrogramannya.

Program menggunakan GitHub API dan library Requests untuk mengambil data.

### 2. REST API Mahasiswa

REST API ini dibuat menggunakan Flask untuk mengelola data mahasiswa.

Data mahasiswa terdiri dari:
- ID mahasiswa.
- Nama mahasiswa.
- Jurusan.

API menyediakan empat metode:

| Metode | Endpoint | Fungsi |
|---|---|---|
| GET | `/mahasiswa` | Menampilkan semua data mahasiswa |
| POST | `/mahasiswa` | Menambahkan data mahasiswa |
| PUT | `/mahasiswa/<id>` | Mengubah data mahasiswa |
| DELETE | `/mahasiswa/<id>` | Menghapus data mahasiswa |

### 3. Client API

File `client.py` digunakan untuk mengakses REST API yang telah dibuat menggunakan library Requests.

Program ini melakukan pengujian terhadap metode GET, POST, PUT, dan DELETE, kemudian menampilkan status code dan hasil respons dari server.

## Teknologi yang Digunakan

- Python: Bahasa pemrograman utama.
- Flask: Framework untuk membuat REST API.
- Requests: Library untuk melakukan HTTP request.
- Git: Sistem pengelolaan versi kode.
- GitHub: Platform penyimpanan repository secara online.
- JSON: Format pertukaran data API.
- Visual Studio Code: Editor untuk menulis dan menjalankan program.

## Struktur Folder

```text
tugas-api-github/
│
├── venv/
│
├── main.py
├── app.py
├── client.py
├── README.md
└── .gitignore
```

Keterangan:
- `main.py`: Program untuk mengambil informasi profil dan repository GitHub.
- `app.py`: Program server REST API menggunakan Flask.
- `client.py`: Program untuk mengakses dan menguji REST API.
- `README.md`: Dokumentasi project.
- `.gitignore`: Mengatur file dan folder yang tidak perlu dimasukkan ke repository GitHub.
- `venv/`: Folder lingkungan virtual Python.

## Cara Menjalankan Program

### A. Menjalankan GitHub Profile Viewer

1. Aktifkan virtual environment.
2. Pastikan library Requests sudah terpasang.
3. Jalankan perintah:

```bash
python main.py
```

4. Masukkan username GitHub yang ingin dicari.
5. Program akan menampilkan informasi profil dan lima repository pertama.

### B. Menjalankan REST API Mahasiswa

1. Aktifkan virtual environment.
2. Jalankan server Flask menggunakan perintah:

```bash
python app.py
```

3. Server akan berjalan pada alamat:

```text
http://127.0.0.1:5000
```

4. Buka alamat berikut untuk melihat data mahasiswa:

```text
http://127.0.0.1:5000/mahasiswa
```

### C. Menguji REST API

Biarkan server Flask tetap berjalan, kemudian buka terminal baru dan jalankan:

```bash
python client.py
```

Program akan melakukan pengujian GET, POST, PUT, dan DELETE secara berurutan.

## Status Code

Status code yang digunakan dalam REST API:

| Status Code | Keterangan |
|---|---|
| 200 | Permintaan berhasil |
| 201 | Data berhasil dibuat |
| 400 | Data yang dikirim tidak lengkap atau tidak valid |
| 404 | Data mahasiswa tidak ditemukan |

## Kesimpulan

Melalui project ini, saya mempelajari cara menggunakan API untuk mengambil data dari GitHub, membuat REST API sederhana menggunakan Flask, serta mengakses API menggunakan library Requests.

Selain itu, project ini juga membantu memahami penggunaan Git dan GitHub untuk menyimpan, mengelola, dan membagikan source code secara online.
