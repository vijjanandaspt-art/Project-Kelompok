hasilPanen = []
jumlah  = 0
def tampilUtama():
    print("="*25)
    print("Selamat Datang")
    print("Program Pencatatan Hasil Panen")
    print("\nBy Arduino Boi")
    print("="*25)

tampilUtama()
def tambahData():
    banyak = int(input("Masukkan berapa banyak petani = "))

    for i in range(banyak):
        nama = input("Masukkan nama anda = ")
        jumlah = int(input("Masukkan jumlah tanaman yang anda panen = "))
        if jumlah != 0:
                for i in range(jumlah):
                    tanaman = input(f"Masukkan tanaman ke-{i+1} = ")
                    berat = int(input(f"Masukkan berat tanaman ke-{i+1} (dalam kg) = "))
                    hasilPanen.append([nama, tanaman, berat])
tambahData()
print("\nData Hasil Panen:")
for data in hasilPanen:
    totalPetani = len(hasilPanen)
    print(f"Nama = {data[0]} Tanaman = {data[1]} Berat = {data[2]}")






