def tambahData():
    nama = input("Masukkan nama anda = ")
    if not nama:
        print("Nama tidak boleh kosong")
        return

    banyak = int(input("Masukkan berapa banyak tipe tanaman = "))
    hasilPanen = []

    for i in range(1, banyak + 1):
        tanaman = input(f"Masukkan tanaman ke-{i} = ")
        berat = int(input(f"Masukkan berat tanaman ke-{i} (dalam kg) = "))
        hasilPanen.append([nama, tanaman, berat])

    return hasilPanen


print(tambahData())
