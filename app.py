
from flask import Flask, jsonify, request

app = Flask(__name__)

# Data sementara mahasiswa
mahasiswa = [
    {
        "id": 1,
        "nama": "Andi",
        "jurusan": "Informatika"
    },
    {
        "id": 2,
        "nama": "Budi",
        "jurusan": "Sistem Informasi"
    }
]


# =====================================
# METHOD GET
# Mengambil semua data mahasiswa
# =====================================

@app.route('/mahasiswa', methods=['GET'])
def get_mahasiswa():
    return jsonify(mahasiswa), 200


# =====================================
# METHOD POST
# Menambahkan data mahasiswa
# =====================================

@app.route('/mahasiswa', methods=['POST'])
def tambah_mahasiswa():
    data = request.get_json()

    if not data or 'nama' not in data or 'jurusan' not in data:
        return jsonify({
            "pesan": "Nama dan jurusan harus diisi"
        }), 400

    mahasiswa_baru = {
        "id": max([m["id"] for m in mahasiswa], default=0) + 1,
        "nama": data["nama"],
        "jurusan": data["jurusan"]
    }

    mahasiswa.append(mahasiswa_baru)

    return jsonify({
        "pesan": "Data mahasiswa berhasil ditambahkan",
        "data": mahasiswa_baru
    }), 201


# =====================================
# METHOD PUT
# Mengubah data mahasiswa
# =====================================

@app.route('/mahasiswa/<int:id>', methods=['PUT'])
def ubah_mahasiswa(id):
    data = request.get_json()

    if not data or 'nama' not in data or 'jurusan' not in data:
        return jsonify({
            "pesan": "Nama dan jurusan harus diisi"
        }), 400

    for m in mahasiswa:
        if m["id"] == id:
            m["nama"] = data["nama"]
            m["jurusan"] = data["jurusan"]

            return jsonify({
                "pesan": "Data mahasiswa berhasil diubah",
                "data": m
            }), 200

    return jsonify({
        "pesan": "Mahasiswa tidak ditemukan"
    }), 404


# =====================================
# METHOD DELETE
# Menghapus data mahasiswa
# =====================================

@app.route('/mahasiswa/<int:id>', methods=['DELETE'])
def hapus_mahasiswa(id):
    for m in mahasiswa:
        if m["id"] == id:
            mahasiswa.remove(m)

            return jsonify({
                "pesan": "Data mahasiswa berhasil dihapus"
            }), 200

    return jsonify({
        "pesan": "Mahasiswa tidak ditemukan"
    }), 404


# =====================================
# MENJALANKAN SERVER
# =====================================

if __name__ == '__main__':
    app.run(debug=True)
