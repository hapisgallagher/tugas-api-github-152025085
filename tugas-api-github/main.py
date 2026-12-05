
import requests

# =====================================
# FUNGSI MENGAMBIL DATA USER GITHUB
# =====================================

def ambil_user(username):
    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url, timeout=15)

        print("Status API User:", response.status_code)

        if response.status_code == 200:
            return response.json()
        else:
            print("Pesan:", response.text)
            return None

    except requests.exceptions.RequestException as e:
        print("Koneksi bermasalah:", e)
        return None


# =====================================
# FUNGSI MENGAMBIL DATA REPOSITORY
# =====================================

def ambil_repo(username):
    url = f"https://api.github.com/users/{username}/repos"

    try:
        response = requests.get(url, timeout=15)

        print("Status API Repository:", response.status_code)

        if response.status_code == 200:
            return response.json()
        else:
            print("Pesan:", response.text)
            return None

    except requests.exceptions.RequestException as e:
        print("Koneksi bermasalah:", e)
        return None


# =====================================
# FUNGSI MENAMPILKAN PROFIL
# =====================================

def tampilkan_profil(data):
    print("\n================================")
    print("         PROFIL GITHUB")
    print("================================")

    print("Username       :", data["login"])
    print("Nama           :", data["name"])
    print("Public Repos   :", data["public_repos"])
    print("Followers      :", data["followers"])
    print("Following      :", data["following"])
    print("Tanggal Dibuat :", data["created_at"])

    print("================================")


# =====================================
# PROGRAM UTAMA
# =====================================

print("\n================================")
print("       GITHUB PROFILE VIEWER")
print("================================")

username = input("Masukkan username GitHub: ").strip()

data = ambil_user(username)

if data is None:
    print("\nGagal mengambil profil GitHub.")
else:
    tampilkan_profil(data)

    repos = ambil_repo(username)

    if repos is not None:
        print("\n================================")
        print("       5 REPOSITORY PERTAMA")
        print("================================")

        for repo in repos[:5]:
            print("Nama Repository :", repo["name"])
            print("Bahasa           :", repo["language"])
            print("--------------------------------")
    else:
        print("Gagal mengambil data repository.")
