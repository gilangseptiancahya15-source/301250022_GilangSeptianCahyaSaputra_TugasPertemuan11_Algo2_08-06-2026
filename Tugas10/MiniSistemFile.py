#Nama Program : Mini Sistem CLI - Tugas 10 (Integrasi File)
#Nim           : 301250022
#Nama Pembuat  : Gilang Septian Cahya Saputra
#Tanggal       : 08 Juni 2026
#Deskripsi     : Sistem dengan fitur simpan data ke file dan baca saat startup

import os
import json
from datetime import datetime

FILE_DATA = "data.json"
FILE_LOG  = "aktivitas.log"

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# ─────────────────────────────────────────────
# FILE: Baca data saat program dijalankan
# ─────────────────────────────────────────────
def baca_file():
    """Membaca database dari file JSON. Dipanggil saat startup."""
    if os.path.exists(FILE_DATA):
        with open(FILE_DATA, "r") as f:
            raw = json.load(f)
            # JSON key selalu string, ubah kembali ke int
            return {int(k): v for k, v in raw.items()}
    else:
        # Data default jika file belum ada
        return {
            1: 45, 2: 12, 3: 78, 4: 23, 5: 56,
            6: 89, 7: 11, 8: 67, 9: 34, 10: 90,
            11: 21, 12: 43, 13: 65, 14: 10, 15: 99,
            16: 54, 17: 32, 18: 76, 19: 18, 20: 5
        }

def simpan_file():
    """Menyimpan database ke file JSON."""
    with open(FILE_DATA, "w") as f:
        json.dump(database, f, indent=2)
    catat_log("SIMPAN", "Data berhasil disimpan ke file")
    print(f"Data berhasil disimpan ke '{FILE_DATA}'")

def catat_log(aktivitas, keterangan=""):
    """Menulis log aktivitas pengguna ke file log."""
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(FILE_LOG, "a") as f:
        f.write(f"[{waktu}] USER:gilang | AKTIVITAS:{aktivitas} | {keterangan}\n")

# Muat data saat program dimulai
database = baca_file()
catat_log("START", "Program dijalankan")

def next_id():
    return max(database.keys()) + 1 if database else 1

# ── 1. Tampilkan Data ────────────────────────
def tampil():
    print("\n{'ID': 'Nilai'}")
    print("-" * 20)
    for id_, nilai in database.items():
        print(f"  {id_:>3} : {nilai}")
    print(f"\nTotal data: {len(database)}")
    catat_log("TAMPIL", f"Menampilkan {len(database)} data")

# ── 2. Tambah Data ───────────────────────────
def tambah():
    jumlah = int(input("Berapa data yang ingin ditambahkan? "))
    ditambah = []
    for i in range(jumlah):
        angka = int(input(f"  Masukkan data ke-{i+1}: "))
        id_baru = next_id()
        database[id_baru] = angka
        ditambah.append(angka)
        print(f"  → ID {id_baru} = {angka}")
    simpan_file()
    catat_log("TAMBAH", f"Menambahkan {jumlah} data: {ditambah}")
    print("Data berhasil ditambahkan dan disimpan!")

# ── 3. Hapus Data by ID ──────────────────────
def hapus():
    tampil()
    id_hapus = int(input("\nMasukkan ID yang akan dihapus: "))
    if id_hapus in database:
        nilai_hapus = database.pop(id_hapus)
        simpan_file()
        catat_log("HAPUS", f"Menghapus ID {id_hapus} (nilai={nilai_hapus})")
        print(f"ID {id_hapus} (nilai={nilai_hapus}) berhasil dihapus.")
    else:
        print(f"ID {id_hapus} tidak ditemukan.")

# ── 4. Bubble Sort ───────────────────────────
def bubble():
    arr = list(database.values())
    langkah = 0
    for i in range(len(arr)):
        for j in range(len(arr) - 1 - i):
            langkah += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    print("\nHasil Bubble Sort:", arr)
    print("Jumlah perbandingan:", langkah)
    catat_log("SORT", f"Bubble Sort – {langkah} perbandingan")

# ── 5. Insertion Sort ────────────────────────
def insertion():
    arr = list(database.values())
    langkah = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            langkah += 1
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    print("\nHasil Insertion Sort:", arr)
    print("Jumlah perbandingan:", langkah)
    catat_log("SORT", f"Insertion Sort – {langkah} perbandingan")

# ── 6. Linear Search ────────────────────────
def linear():
    tampil()
    target = int(input("\nCari angka: "))
    langkah, hasil = 0, []
    for id_, nilai in database.items():
        langkah += 1
        if nilai == target:
            hasil.append(id_)
    if hasil:
        print(f"Data {target} ditemukan di ID: {hasil}")
    else:
        print("Data tidak ditemukan.")
    print("Jumlah langkah:", langkah)
    catat_log("CARI", f"Linear Search target={target} – ditemukan: {bool(hasil)}")

# ── 7. Cari by ID (O(1)) ─────────────────────
def cari_id():
    id_cari = int(input("\nMasukkan ID: "))
    if id_cari in database:
        print(f"ID {id_cari} → Nilai: {database[id_cari]}")
    else:
        print(f"ID {id_cari} tidak ditemukan.")
    catat_log("CARI_ID", f"Cari ID={id_cari}")

# ── 8. Binary Search ─────────────────────────
def binary():
    arr = sorted(database.values())
    print("\nData Terurut:", arr)
    target = int(input("\nCari angka: "))
    awal, akhir, langkah = 0, len(arr) - 1, 0
    while awal <= akhir:
        tengah = (awal + akhir) // 2
        langkah += 1
        if arr[tengah] == target:
            print(f"Data ditemukan di posisi ke-{tengah} (data terurut)")
            print("Jumlah langkah:", langkah)
            catat_log("CARI", f"Binary Search target={target} – ditemukan")
            return
        elif target < arr[tengah]:
            akhir = tengah - 1
        else:
            awal = tengah + 1
    print("Data tidak ditemukan.")
    print("Jumlah langkah:", langkah)
    catat_log("CARI", f"Binary Search target={target} – tidak ditemukan")

# ── 9. Tampilkan Log ─────────────────────────
def lihat_log():
    if os.path.exists(FILE_LOG):
        with open(FILE_LOG, "r") as f:
            isi = f.readlines()
        print(f"\n=== LOG AKTIVITAS ({len(isi)} entri) ===")
        for baris in isi[-20:]:   # tampilkan 20 terakhir
            print(baris, end="")
    else:
        print("File log belum ada.")

# ── MENU ─────────────────────────────────────
while True:
    clear()
    print(" ===== MINI SISTEM SEARCHING & SORTING (File Integration) ===== ")
    print("Nim          : 301250022")
    print("Nama Pembuat : Gilang Septian Cahya Saputra")
    print("Tugas        : Pertemuan 11 – Tugas 10")
    print()
    print("===== MENU =====")
    print("1. Tampilkan Data")
    print("2. Tambah Data")
    print("3. Hapus Data")
    print("4. Bubble Sort")
    print("5. Insertion Sort")
    print("6. Linear Search")
    print("7. Cari by ID  (O(1))")
    print("8. Binary Search")
    print("9. Lihat Log Aktivitas")
    print("10. Keluar")

    pilih = input("\nPilih menu: ")
    if   pilih == "1":  tampil()
    elif pilih == "2":  tambah()
    elif pilih == "3":  hapus()
    elif pilih == "4":  bubble()
    elif pilih == "5":  insertion()
    elif pilih == "6":  linear()
    elif pilih == "7":  cari_id()
    elif pilih == "8":  binary()
    elif pilih == "9":  lihat_log()
    elif pilih == "10":
        catat_log("EXIT", "Program ditutup")
        print("\nData otomatis tersimpan. Program selesai.")
        break
    else:
        print("\nPilihan tidak valid.")

    input("\nTekan Enter untuk lanjut...")
