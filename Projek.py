
import statistics  


petani_data = {}

def tampilUtama():
    print("="*40)
    print("Selamat Datang")
    print("Program Pencatatan Hasil Panen")
    print("Powered By doa Ibu")
    print("\nBy Arduino Boi")
    print("="*40)

def tampilkan_menu():
    print("\n=== Menu Program Pencatatan Hasil Panen ===")
    print("1. Create - Tambah Data Petani")
    print("2. Read - Lihat Data Petani")
    print("3. Update - Edit Data Petani")
    print("4. Delete - Hapus Data Petani")
    print("5. Statistik - Lihat Statistik Petani")
    print("6. Keluar")
    return input("Pilih opsi (1-6): ")

def create_petani():
    nama = input("Masukkan nama petani: ").strip()
    if nama in petani_data:
        print("Petani dengan nama tersebut sudah ada! Gunakan update untuk mengedit.")
        return
    try:
        jumlah_tanaman = int(input("Masukkan jumlah tanaman yang dipanen: "))
        if jumlah_tanaman <= 0:
            print("Jumlah tanaman harus lebih dari 0!")
            return
        tanaman_list = []
        for i in range(jumlah_tanaman):
            tanaman = input(f"Masukkan nama tanaman ke-{i+1}: ").strip()
            berat = float(input(f"Masukkan berat tanaman ke-{i+1} (kg): "))
            tanaman_list.append({"tanaman": tanaman, "berat": berat})
        petani_data[nama] = tanaman_list
        print(f"Data petani {nama} berhasil ditambahkan!")
    except ValueError:
        print("Input tidak valid! Pastikan angka dimasukkan dengan benar.")

def read_petani():
    if not petani_data:
        print("Tidak ada data petani.")
        return
    print("\n=== Daftar Data Petani ===")
    for nama, tanaman_list in petani_data.items():
        print(f"\nPetani: {nama}")
        for item in tanaman_list:
            print(f"  Tanaman: {item['tanaman']}, Berat: {item['berat']} kg")

def update_petani():
    nama = input("Masukkan nama petani yang ingin diupdate: ").strip()
    if nama not in petani_data:
        print("Petani tidak ditemukan!")
        return
    print(f"Data saat ini untuk {nama}:")
    for i, item in enumerate(petani_data[nama]):
        print(f"  {i+1}. Tanaman: {item['tanaman']}, Berat: {item['berat']} kg")
    
    try:
        index = int(input("Masukkan nomor tanaman yang ingin diupdate (1-based): ")) - 1
        if index < 0 or index >= len(petani_data[nama]):
            print("Nomor tanaman tidak valid!")
            return
        tanaman_baru = input(f"Masukkan nama tanaman baru (tekan Enter untuk skip): ").strip() or petani_data[nama][index]["tanaman"]
        berat_baru = input(f"Masukkan berat baru (kg, tekan Enter untuk skip): ").strip()
        berat_baru = float(berat_baru) if berat_baru else petani_data[nama][index]["berat"]
        petani_data[nama][index] = {"tanaman": tanaman_baru, "berat": berat_baru}
        print(f"Data tanaman ke-{index+1} untuk {nama} berhasil diupdate!")
    except ValueError:
        print("Input tidak valid!")

def delete_petani():
    nama = input("Masukkan nama petani yang ingin dihapus: ").strip()
    if nama in petani_data:
        del petani_data[nama]
        print(f"Data petani {nama} berhasil dihapus!")
    else:
        print("Petani tidak ditemukan!")

def lihat_statistik():
    if not petani_data:
        print("Tidak ada data petani untuk statistik.")
        return
    
    print("\n=== Statistik Keseluruhan ===")
    total_petani = len(petani_data)
    total_tanaman = sum(len(tanaman_list) for tanaman_list in petani_data.values())
    total_berat = sum(item["berat"] for tanaman_list in petani_data.values() for item in tanaman_list)
    berat_list = [item["berat"] for tanaman_list in petani_data.values() for item in tanaman_list]
    rata_rata_berat = statistics.mean(berat_list) if berat_list else 0
    
    print(f"Total Petani: {total_petani}")
    print(f"Total Tanaman: {total_tanaman}")
    print(f"Total Berat Panen: {total_berat:.2f} kg")
    print(f"Rata-rata Berat per Tanaman: {rata_rata_berat:.2f} kg")
    
    print("\n=== Statistik Per Petani ===")
    for nama, tanaman_list in petani_data.items():
        jumlah_tanaman = len(tanaman_list)
        total_berat_petani = sum(item["berat"] for item in tanaman_list)
        rata_rata_berat_petani = statistics.mean([item["berat"] for item in tanaman_list]) if tanaman_list else 0
        print(f"Petani: {nama}")
        print(f"  Jumlah Tanaman: {jumlah_tanaman}")
        print(f"  Total Berat: {total_berat_petani:.2f} kg")
        print(f"  Rata-rata Berat per Tanaman: {rata_rata_berat_petani:.2f} kg")

tampilUtama()
while True:
    pilihan = tampilkan_menu()
    if pilihan == "1":
        create_petani()
    elif pilihan == "2":
        read_petani()
    elif pilihan == "3":
        update_petani()
    elif pilihan == "4":
        delete_petani()
    elif pilihan == "5":
        lihat_statistik()
    elif pilihan == "6":
        print("Terima kasih telah menggunakan program ini!")
        break
    else:
        print("Pilihan tidak valid! Silakan coba lagi.")
