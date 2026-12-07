# Set adalah tipe data Python yang bisa menyimpan banyak data dalam satu variabel.
buah = {"Apel", "Jeruk", "Mangga", "Apel"}

print(buah)

# List
angka = [1, 2, 2, 3]

# Tuple
angka = (1, 2, 2, 3)

# Set
angka = {1, 2, 2, 3}

# Menambahkan Data dengan add()
buah = {"Apel", "Jeruk"}

buah.add("Mangga")

print(buah)

# Menghapus Data dengan remove()
buah = {"Apel", "Jeruk", "Mangga"}

buah.remove("Jeruk")

print(buah)

# Menggunakan discard(), Mirip dengan remove(), tetapi lebih aman jika data tidak ditemukan.
buah = {"Apel", "Jeruk"}

buah.discard("Mangga")

print(buah)

# Menghitung Jumlah Data dengan len()
angka = {10, 20, 30, 40}

print(len(angka))

# Menggunakan Perulangan for
buah = {"Apel", "Jeruk", "Mangga"}

for item in buah:
    print(item)
    