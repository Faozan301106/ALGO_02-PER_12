# ======================================
# MINI PROJECT
# SISTEM KASIR CUCI MOTOR
# ======================================

transaksi = {}

# Tambah transaksi
def tambah_transaksi():
    kode = input("Kode Transaksi : ")

    if kode in transaksi:
        print("Kode transaksi sudah ada!")
        return

    nama = input("Nama Pelanggan : ")
    motor = input("Jenis Motor    : ")
    paket = input("Paket Cuci (Reguler/Steam) : ").lower()

    if paket == "reguler":
        harga = 15000
    elif paket == "steam":
        harga = 25000
    else:
        print("Paket tidak tersedia!")
        return

    transaksi[kode] = {
        "nama": nama,
        "motor": motor,
        "paket": paket,
        "harga": harga
    }

    print("Transaksi berhasil ditambahkan.")


# Tampilkan transaksi
def tampilkan_transaksi():
    if len(transaksi) == 0:
        print("Belum ada transaksi.")
        return

    print("\n========== DATA TRANSAKSI ==========")
    print("{:<8} {:<15} {:<15} {:<10} {:>10}".format(
        "Kode", "Nama", "Motor", "Paket", "Harga"))

    for kode, data in transaksi.items():
        print("{:<8} {:<15} {:<15} {:<10} Rp{:>7}".format(
            kode,
            data["nama"],
            data["motor"],
            data["paket"],
            data["harga"]
        ))


# Cari transaksi
def cari_transaksi():
    kode = input("Masukkan kode transaksi : ")

    if kode in transaksi:
        data = transaksi[kode]
        print("\nData Ditemukan")
        print("Nama   :", data["nama"])
        print("Motor  :", data["motor"])
        print("Paket  :", data["paket"])
        print("Harga  : Rp", data["harga"])
    else:
        print("Transaksi tidak ditemukan.")


# Hapus transaksi
def hapus_transaksi():
    kode = input("Kode transaksi yang dihapus : ")

    if kode in transaksi:
        del transaksi[kode]
        print("Transaksi berhasil dihapus.")
    else:
        print("Transaksi tidak ditemukan.")


# Hitung pendapatan
def total_pendapatan():
    total = 0

    for data in transaksi.values():
        total += data["harga"]

    print("Total Pendapatan : Rp", total)


# ===========================
# PROGRAM UTAMA
# ===========================

while True:

    print("\n===== KASIR CUCI MOTOR =====")
    print("1. Tambah Transaksi")
    print("2. Tampilkan Transaksi")
    print("3. Cari Transaksi")
    print("4. Hapus Transaksi")
    print("5. Total Pendapatan")
    print("6. Keluar")

    pilih = input("Pilih Menu : ")

    if pilih == "1":
        tambah_transaksi()

    elif pilih == "2":
        tampilkan_transaksi()

    elif pilih == "3":
        cari_transaksi()

    elif pilih == "4":
        hapus_transaksi()

    elif pilih == "5":
        total_pendapatan()

    elif pilih == "6":
        print("Terima kasih telah menggunakan program.")
        break

    else:
        print("Menu tidak tersedia.")