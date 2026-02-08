import os

File = "mahasiswa.txt"

if not os.path.exists(File):
    with open(File, "w") as f:
        f.write("Nama, NIM, Nilai\n")

def tambah_data():
    nama = input("Masukkan Nama Mahasiswa: ")
    nim = input("Masukkan NIM Mahasiswa: ")
    nilai = input("Masukkan Nilai Mahasiswa: ")

    with open(File, "a") as f:
        f.write(f"{nama},{nim},{nilai}\n")
    print("Data berhasil ditambahkan.")


def lihat_data():
    with open(File, "r") as f:
        data = f.readlines()
    
    if len(data) <= 1:
        print("Tidak ada data mahasiswa.")
        return
    
    print("Data Mahasiswa:")
    for line in data [1:]:  # Skip header line
        nama, nim, nilai = line.strip().split(",")
        print(f"Nama: {nama}, NIM: {nim}, Nilai: {nilai}")
    print()

def nilai_ratarata():
    with open(File, "r") as f:
        data = f.readlines()[1:]
    
    if not data:
        print("Tidak ada data mahasiswa untuk dihitung rata-rata.")
        return
    
    total_nilai = 0
    jumlah_mahasiswa = 0

    for line in data:
        nilai = line.strip().split(",")
        total_nilai += float(nilai[2])  
        jumlah_mahasiswa += 1

    rata_rata = total_nilai / jumlah_mahasiswa
    print(f"Nilai Rata-rata Mahasiswa: {rata_rata:.2f}")

def hapus_data(hapus_nim):
    with open(File, "r") as f:
        data = f.readlines()
    
    with open(File, "w") as f:
        f.write("Nama, NIM, Nilai\n")
        for line in data[1:]:
            nama, nim, nilai = line.strip().split(",")
            if nim != hapus_nim:
                f.write(f"{nama},{nim},{nilai}\n")
    print("Data mahasiswa dengan NIM tersebut telah dihapus.")

while True:
    print("\nMenu:")
    print("1. Tambah Data Mahasiswa")
    print("2. Lihat Data Mahasiswa")
    print("3. Hitung Nilai Rata-rata")
    print("4. Hapus Data Mahasiswa")
    print("5. Keluar")

    pilihan = input("Pilih menu (1-4): ")

    if pilihan == "1":
        tambah_data()
    elif pilihan == "2":
        lihat_data()
    elif pilihan == "3":
        nilai_ratarata()
    elif pilihan == "4":
        print("Keluar dari program.")
        break
    else:
        print("Pilihan tidak valid. Silakan coba lagi.")