import datetime as dt

print("Perhitungan Usia\n")
print("Masukkan Data Kelahiran Anda!\n")

tanggal = int(input("Masukkan Tanggal Lahir Anda  : "))
bulan = int(input("Masukkan Bulan Lahir Anda    : "))
tahun = int(input("Masukkan Tahun Lahir Anda    : "))

lahir_pada = dt.date(tahun, bulan, tanggal)
print(f"Anda Lahir Pada : {lahir_pada:%A}, {lahir_pada}")

sekarang = dt.date.today()
print(f"Hari ini adalah {sekarang:%A}, {sekarang}")

umur = sekarang - lahir_pada
usia_hari = umur.days
usia_tahun = usia_hari // 365
usia_bulan = (usia_hari % 365) // 30

print(f"Usia Anda Sekarang Adalah : {usia_tahun} Tahun, {usia_bulan} Bulan")

