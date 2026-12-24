nama = input ("Masukkan nama:") .strip()
nim = input ("Masukkan nim: ") .strip()

print("======= MANIPULASI STRING ========")

print("Nama Kapital : ", nama.upper())
print("Nama Title : ", nama.title())
print("Panjang nama : ", len(nama))
print("Huruf Pertama : ", nama[0])
print("Huruf Terakhir : ", nama[-1])
print("Awal NIM : ", nim[0:2])
print("Akhir NIM : ", nim[-2:])
print("NIM Diulang : ", nim * 2)

print("===================================")