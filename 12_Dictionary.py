# Dictionary adalah tipe data Python yang digunakan untuk menyimpan data dalam bentuk pasangan key dan value.
mahasiswa = {
    "nama": "Raga",
    "umur": 20,
    "jurusan": "Informatika"
}

print(mahasiswa)

# Mengambil Data Dictionary
mahasiswa = {
    "nama": "Raga",
    "umur": 20,
    "jurusan": "Informatika"
}

print(mahasiswa["nama"]) #Kalau List mengambil data menggunakan index, Dictionary mengambil data menggunakan key.
print(mahasiswa["umur"])

# Mengubah Data Dictionary
mahasiswa = {
    "nama": "Raga",
    "umur": 20
}

mahasiswa["umur"] = 21

print(mahasiswa) #Kita bisa mengubah value menggunakan key.

# Menambahkan Data Baru
mahasiswa = {
    "nama": "Raga",
    "umur": 20
}

mahasiswa["jurusan"] = "Informatika"

print(mahasiswa)

# Menghapus Data dengan pop()
mahasiswa = {
    "nama": "Raga",
    "umur": 20,
    "jurusan": "Informatika"
}

mahasiswa.pop("umur")

print(mahasiswa)

# Menggunakan keys(), values(), dan items()
mahasiswa = {
    "nama": "Raga",
    "umur": 20
}

print(mahasiswa.keys())
print(mahasiswa.values())
print(mahasiswa.items())

# Menggunakan Dictionary dengan Perulangan
mahasiswa = {
    "nama": "Raga",
    "umur": 20,
    "jurusan": "Informatika"
}

for key, value in mahasiswa.items():
    print(key, ":", value)