import math

print("===== PROGRAM DERET MACLAURIN =====")

# Input nilai x
x = 0.2

# Perhitungan Deret Maclaurin Orde 4
suku0 = 1
suku1 = x
suku2 = (x**2) / math.factorial(2)
suku3 = (x**3) / math.factorial(3)
suku4 = (x**4) / math.factorial(4)

# Total hasil pendekatan
hasil_maclaurin = (
    suku0 +
    suku1 +
    suku2 +
    suku3 +
    suku4
)

# Nilai aktual
nilai_aktual = math.exp(x)

# Hitung galat
error = abs(nilai_aktual - hasil_maclaurin)

# Output
print("\nNilai x =", x)

print("\nPerhitungan:")
print("Suku 0 =", suku0)
print("Suku 1 =", suku1)
print("Suku 2 =", round(suku2, 6))
print("Suku 3 =", round(suku3, 6))
print("Suku 4 =", round(suku4, 6))

print("\n===== HASIL PROGRAM =====")
print("Hasil Deret Maclaurin =", round(hasil_maclaurin, 6))
print("Nilai Aktual e^x      =", round(nilai_aktual, 6))
print("Galat Absolut         =", round(error, 6))

# Interpretasi kasus
pengunjung_awal = 100

prediksi = pengunjung_awal * hasil_maclaurin

print("\n===== INTERPRETASI KASUS =====")
print("Pengunjung awal =", pengunjung_awal, "orang/hari")
print("Prediksi pengunjung =", round(prediksi), "orang/hari")