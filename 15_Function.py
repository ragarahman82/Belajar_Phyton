# Function adalah sekumpulan kode yang dibuat untuk menjalankan tugas tertentu dan bisa dipanggil berkali-kali.
def sapa():
    print("Halo Raga")

sapa()
sapa()
sapa()

# Cara Membuat Function
def perkenalan(): # Untuk membuat Function, kita menggunakan kata kunci def.
    print("Halo, nama saya Raga")
    print("Saya mahasiswa Informatika")

perkenalan()

# Function dengan Parameter
def sapa(nama): # nama disebut parameter, yaitu tempat untuk menerima data.
    print("Halo", nama)

sapa("Raga") # "Raga" disebut argumen, yaitu nilai yang dikirim ke Function.
sapa("Rahman")
sapa("Ahmad")

# Function dengan Dua Parameter
def tambah(a, b):
    hasil = a + b
    print(hasil)

tambah(10, 5)
tambah(20, 30)

# Function dengan return
def tambah(a, b):          # Apa perbedaan print() dan return?
    hasil = a + b          # print() hanya menampilkan hasil ke layar.
    return hasil           # return mengembalikan hasil agar bisa digunakan kembali oleh kode lain.

total = tambah(10, 5)

print(total)

# Contoh lain:
def kali(a, b):
    return a * b

hasil = kali(5, 4)

hasil_akhir = hasil + 10

print(hasil_akhir)

# Function dengan Default Parameter
def sapa(nama="Teman"):    # Default parameter adalah nilai bawaan jika kita tidak memberikan argumen.
    print("Halo", nama)

sapa()
sapa("Raga")

#