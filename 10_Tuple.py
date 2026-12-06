# Tuple adalah tipe data Python yang mirip dengan List, yaitu bisa menyimpan banyak data dalam satu variabel.
buah = ["Apel", "Jeruk", "Mangga"]

buah[0] = "Pisang"

print(buah)

# Mengambil Data tuple 
buah = ("Apel", "Jeruk", "Mangga")

print(buah[0])
print(buah[1])
print(buah[2])

# Menghitung jumlah data tuple
buah = ("Apel", "Jeruk", "Mangga")

print(len(buah))

#Menggunakan Perulangan pada Tuple
buah = ("Apel", "Jeruk", "Mangga")

for item in buah:
    print(item)