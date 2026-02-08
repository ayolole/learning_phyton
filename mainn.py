import pandas as pd
import os
FILE = "mahasiswa.csv"

if not os.path.exists(FILE):
    df = pd.DataFrame(columns=["Nama", "NIM", "Nilai"])
    df.to_csv(FILE, index=False)

def tambah_data():
    nama =  input("Masukkan Nama Mahasiswa: ")
    nim = input ("Masukkan NIM Mahasiswa: ")
    nilai = input("Masukkan Nilai Mahasiswa: ")

    df = pd.read_csv(FILE)
    df = pd.concat([df, pd.DataFrame([[nama, nim, nilai]], columns=["Nama", "NIM", "Nilai"])], ignore_index=True)
    df.to_csv(FILE, index=False)
    print("Data berhasil ditambahkan.")

def lihat_data():
    df = pd.read_csv(FILE)
    if df.empty:
        print("Tidak ada data mahasiswa.")
    else:
        print("Data Mahasiswa:")
        print(df)

def nilai_ratarata():
    df = pd.read_csv(FILE)
    if df.empty:
        print("Tidak ada data mahasiswa untuk dihitung rata-rata.")
    else:
        print(f"Nilai Rata-rata Mahasiswa: {df['Nilai'].mean():.2f}")

def hapus_data():
    nim = input("Masukkan NIM Mahasiswa yang akan dihapus: ")
    df = pd.read_csv(FILE)

    if nim not in df['NIM'].values:
        print("NIM tidak ditemukan.")
        return

    df = df[df["NIM"].astype(str) != nim]
    df.to_csv(FILE, index=False)

    print("Data mahasiswa dengan NIM tersebut telah dihapus.")

while True:
    print("\nMenu:")
    print("1. Tambah Data Mahasiswa")
    print("2. Lihat Data Mahasiswa")
    print("3. Hitung Nilai Rata-rata Mahasiswa")
    print("4. Hapus Data Mahasiswa")
    print("5. Keluar")

    choice = input("Pilih menu (1-5): ")

    if choice == "1":
        tambah_data()
    elif choice == "2":
        lihat_data()
    elif choice == "3":
        nilai_ratarata()
    elif choice == "4":
        hapus_data()
    elif choice == "5":
        print("Keluar dari program.")
        break
    else:
        print("Pilihan tidak valid. Silakan coba lagi.")
