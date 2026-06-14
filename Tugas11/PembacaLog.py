#Nama Program : Sistem Pembaca File Log - Tugas 11
#Nim           : 301250022
#Nama Pembuat  : Gilang Septian Cahya Saputra
#Tanggal       : 08 Juni 2026
#Deskripsi     : Membaca file log, menghitung jumlah aktivitas,
#                dan menghitung user unik menggunakan set

import os
from collections import Counter

FILE_LOG = "aktivitas.log"

# ─────────────────────────────────────────────
# PARSING FILE LOG
# Format tiap baris:
# [YYYY-MM-DD HH:MM:SS] USER:xxx | AKTIVITAS:yyy | keterangan
# ─────────────────────────────────────────────
def baca_log(path):
    """Membaca semua baris log dan mengembalikan list of dict."""
    if not os.path.exists(path):
        print(f"File '{path}' tidak ditemukan!")
        return []

    entri = []
    with open(path, "r") as f:
        for baris in f:
            baris = baris.strip()
            if not baris:
                continue
            try:
                # Ambil waktu: antara '[' dan ']'
                waktu = baris[1:20]

                # Pisah bagian setelah '] '
                bagian = baris[22:].split(" | ")

                user      = bagian[0].split(":")[1]
                aktivitas = bagian[1].split(":")[1]
                keterangan = bagian[2] if len(bagian) > 2 else ""

                entri.append({
                    "waktu"      : waktu,
                    "user"       : user,
                    "aktivitas"  : aktivitas,
                    "keterangan" : keterangan
                })
            except (IndexError, ValueError):
                # Baris tidak sesuai format, lewati
                continue
    return entri

# ─────────────────────────────────────────────
# ANALISIS LOG
# ─────────────────────────────────────────────
def analisis_log(entri):
    # 1. User unik – menggunakan SET
    user_unik = set(e["user"] for e in entri)

    # 2. Hitung tiap jenis aktivitas
    counter_aktivitas = Counter(e["aktivitas"] for e in entri)

    # 3. Aktivitas per user
    aktivitas_per_user = {}
    for e in entri:
        u = e["user"]
        a = e["aktivitas"]
        if u not in aktivitas_per_user:
            aktivitas_per_user[u] = Counter()
        aktivitas_per_user[u][a] += 1

    return user_unik, counter_aktivitas, aktivitas_per_user

# ─────────────────────────────────────────────
# TAMPILKAN LAPORAN
# ─────────────────────────────────────────────
def tampil_laporan(path=FILE_LOG):
    print(f"\n{'='*55}")
    print("       LAPORAN ANALISIS FILE LOG")
    print(f"{'='*55}")
    print(f"File   : {path}")

    entri = baca_log(path)
    if not entri:
        return

    print(f"Total baris valid: {len(entri)}")

    user_unik, counter_aktivitas, aktivitas_per_user = analisis_log(entri)

    # ── Jumlah Aktivitas ──────────────────────
    print(f"\n{'─'*40}")
    print("JUMLAH AKTIVITAS")
    print(f"{'─'*40}")
    print(f"  {'Aktivitas':<20} {'Jumlah':>6}")
    print(f"  {'-'*20} {'-'*6}")
    for akt, jml in sorted(counter_aktivitas.items(), key=lambda x: -x[1]):
        print(f"  {akt:<20} {jml:>6}")
    print(f"  {'─'*20} {'─'*6}")
    print(f"  {'TOTAL':<20} {sum(counter_aktivitas.values()):>6}")

    # ── User Unik (menggunakan set) ───────────
    print(f"\n{'─'*40}")
    print("USER UNIK  (menggunakan set)")
    print(f"{'─'*40}")
    print(f"  Jumlah user unik : {len(user_unik)}")
    print(f"  Daftar           : {sorted(user_unik)}")

    # ── Aktivitas per User ────────────────────
    print(f"\n{'─'*40}")
    print("AKTIVITAS PER USER")
    print(f"{'─'*40}")
    for user in sorted(aktivitas_per_user.keys()):
        total = sum(aktivitas_per_user[user].values())
        rincian = dict(aktivitas_per_user[user])
        print(f"  {user:<10} ({total} aktivitas) → {rincian}")

    print(f"\n{'='*55}")

# ─────────────────────────────────────────────
# MENU INTERAKTIF
# ─────────────────────────────────────────────
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

while True:
    clear()
    print(" ===== SISTEM PEMBACA FILE LOG ===== ")
    print("Nim          : 301250022")
    print("Nama Pembuat : Gilang Septian Cahya Saputra")
    print("Tugas        : Pertemuan 11 – Tugas 11")
    print()
    print("===== MENU =====")
    print("1. Analisis log default  (aktivitas.log)")
    print("2. Analisis log kustom   (masukkan nama file)")
    print("3. Tampilkan isi log mentah")
    print("4. Keluar")

    pilih = input("\nPilih menu: ")

    if pilih == "1":
        tampil_laporan(FILE_LOG)

    elif pilih == "2":
        nama_file = input("Masukkan nama/path file log: ").strip()
        tampil_laporan(nama_file)

    elif pilih == "3":
        target = input(f"Nama file log [{FILE_LOG}]: ").strip() or FILE_LOG
        if os.path.exists(target):
            with open(target, "r") as f:
                print(f"\n=== ISI FILE: {target} ===")
                print(f.read())
        else:
            print(f"File '{target}' tidak ditemukan.")

    elif pilih == "4":
        print("\nProgram selesai.")
        break
    else:
        print("\nPilihan tidak valid.")

    input("\nTekan Enter untuk lanjut...")
