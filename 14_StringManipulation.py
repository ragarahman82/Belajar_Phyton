# String adalah tipe data yang digunakan untuk menyimpan teks atau kumpulan karakter.
nama = "Raga"
kampus = "UNIDA"
jurusan = "Informatika"

print(nama)
print(kampus)
print(jurusan)

# Mengubah Huruf Besar dan Kecil
#A. upper()
nama = "raga rahman"

print(nama.upper())

#B. lower()
nama = "RAGA RAHMAN"

print(nama.lower())

#C. title()
nama = "raga rahman"

print(nama.title())

# Menghitung Jumlah Karakter dengan len()
nama = "Raga"

print(len(nama))
# Cotoh dengan spasi
kalimat = "Halo Raga"

print(len(kalimat))

# Mengganti Teks dengan replace()
kalimat = "Saya belajar Java"

hasil = kalimat.replace("Java", "Python")

print(hasil) #Fungsi replace() digunakan untuk mengganti teks tertentu.

# Menghapus Spasi dengan strip()
nama = "   Raga   "

print(nama.strip()) #Kadang kita mendapatkan input yang memiliki spasi berlebihan di awal atau akhir teks.

# Mengambil Sebagian Teks (Slicing)
nama = "RAHMAN"

print(nama[0:3])

# Mengecek Isi Teks dengan in
kalimat = "Saya sedang belajar Python"

print("Python" in kalimat)
