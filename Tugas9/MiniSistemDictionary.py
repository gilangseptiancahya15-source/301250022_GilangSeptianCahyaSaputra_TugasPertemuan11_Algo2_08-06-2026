#Nama Program : Mini Sistem CLI - Tugas 9 (Refactor ke Dictionary)
#Nim           : 301250022
#Nama Pembuat  : Gilang Septian Cahya Saputra
#Tanggal       : 08 Juni 2026
#Deskripsi     : Refactor sistem dari list ke dictionary untuk penyimpanan
#                dan pencarian yang lebih optimal

import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# ─────────────────────────────────────────────
# Penyimpanan menggunakan dictionary
# Key   : id unik (int, auto-increment)
# Value : nilai angka
# ─────────────────────────────────────────────
database = {
    1: 45, 2: 12, 3: 78, 4: 23, 5: 56,
    6: 89, 7: 11, 8: 67, 9: 34, 10: 90,
    11: 21, 12: 43, 13: 65, 14: 10, 15: 99,
    16: 54, 17: 32, 18: 76, 19: 18, 20: 5
}

def next_id():
    """Ambil ID berikutnya secara otomatis."""
    return max(database.keys()) + 1 if database else 1

# ── 1. Tampilkan Data ────────────────────────
def tampil():
    print("\n{'ID': 'Nilai'}")
    print("-" * 20)
    for id_, nilai in database.items():
        print(f"  {id_:>3} : {nilai}")
    print(f"\nTotal data: {len(database)}")

# ── 2. Tambah Data ───────────────────────────
def tambah():
    jumlah = int(input("Berapa data yang ingin ditambahkan? "))
    for i in range(jumlah):
        angka = int(input(f"  Masukkan data ke-{i+1}: "))
        id_baru = next_id()
        database[id_baru] = angka
        print(f"  → Disimpan dengan ID {id_baru}")
    print("Data berhasil ditambahkan!")

# ── 3. Bubble Sort ───────────────────────────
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

# ── 4. Insertion Sort ────────────────────────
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

# ── 5. Linear Search (optimized via dict) ────
def linear():
    tampil()
    target = int(input("\nCari angka: "))
    langkah = 0
    hasil = []

    # Iterasi dict: O(n) sama dengan list, tapi kita bisa cari by ID juga
    for id_, nilai in database.items():
        langkah += 1
        if nilai == target:
            hasil.append(id_)

    if hasil:
        print(f"Data {target} ditemukan di ID: {hasil}")
    else:
        print("Data tidak ditemukan.")
    print("Jumlah langkah:", langkah)

# ── 6. Cari by ID (O(1) – keunggulan dictionary) ──
def cari_id():
    id_cari = int(input("\nMasukkan ID yang dicari: "))
    if id_cari in database:          # O(1) hash lookup
        print(f"ID {id_cari} → Nilai: {database[id_cari]}")
    else:
        print(f"ID {id_cari} tidak ditemukan.")
    print("Jumlah langkah: 1  (O(1) hash lookup)")

# ── 7. Binary Search ─────────────────────────
def binary():
    arr = sorted(database.values())
    print("\nData Terurut:", arr)
    target = int(input("\nCari angka: "))
    awal, akhir, langkah = 0, len(arr) - 1, 0
    while awal <= akhir:
        tengah = (awal + akhir) // 2
        langkah += 1
        if arr[tengah] == target:
            print(f"Data ditemukan di posisi terurut ke-{tengah}")
            print("Jumlah langkah:", langkah)
            return
        elif target < arr[tengah]:
            akhir = tengah - 1
        else:
            awal = tengah + 1
    print("Data tidak ditemukan.")
    print("Jumlah langkah:", langkah)

# ── MENU ─────────────────────────────────────
while True:
    clear()
    print(" ===== MINI SISTEM SEARCHING & SORTING (Dictionary) ===== ")
    print("Nim          : 301250022")
    print("Nama Pembuat : Gilang Septian Cahya Saputra")
    print("Tugas        : Pertemuan 11 – Tugas 9")
    print()
    print("===== MENU =====")
    print("1. Tampilkan Data")
    print("2. Tambah Data")
    print("3. Bubble Sort")
    print("4. Insertion Sort")
    print("5. Linear Search (cari nilai)")
    print("6. Cari by ID   (O(1) – Dictionary lookup)")
    print("7. Binary Search")
    print("8. Keluar")

    pilih = input("\nPilih menu: ")
    if   pilih == "1": tampil()
    elif pilih == "2": tambah()
    elif pilih == "3": bubble()
    elif pilih == "4": insertion()
    elif pilih == "5": linear()
    elif pilih == "6": cari_id()
    elif pilih == "7": binary()
    elif pilih == "8":
        print("\nProgram selesai.")
        break
    else:
        print("\nPilihan tidak valid.")

    input("\nTekan Enter untuk lanjut...")
