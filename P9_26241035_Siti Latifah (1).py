nama      = input("Masukan Nama Lengkap:")
nim       = input("Masukan Nim:")
nilai     = float(input("Masukkan Nilai Akhir:"))
kehadiran = float(input("Masukkan Kehadiran (%):"))

if nilai >=90:
    huruf ="A"
elif nilai >=80:
    huruf = "B"
elif nilai >=55:
    huruf = "C"
else:
    huruf = "D"
if nilai >= 80 and kehadiran >= 90:
    status = "Lulus"
else:
    status ="Tidak Lulus"

print("===================HASIL=====================")

print("Nama:", nama)
print("Nim:", nim)
print("Nilai Akhir:", nilai)
print("Kehadiran:", kehadiran, "%")
print("grade:", huruf)
print("Status:", status)

print("=============================================")


  
