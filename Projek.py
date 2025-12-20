def tampilUtama():
    print("="*25)
    print("Selamat Datang")
    print("Program Pencatatan Hasil Panen")
    print("\nBy Arduino Boi")
    print("="*25)

def tambahData():
    nama = input("Masukkan nama anda = ")
    if not nama:
         print("Nama tidak boleh kosong")
         return
    banyak = int(input("Masukkan berapa banyak tipe tanaman = "))
    for i in range(1,banyak+1,1):
            tanaman = input("Masukkan tanaman ke%i = "%i+1)
            berat = int(input("Masukkan berat tanaman ke%i (dalam kg)= "%i+1))
            hasilPanen = []
            hasilPanen.append([nama,tanaman,berat])

print(tambahData())


