
# ==================================
# APLIKASI PERPUSTAKAAN MINI
# ==================================

MAX_BUKU = 100

# ARRAY / LIST 10 DATA BUKU
daftar_buku = [
    {"judul": "Laskar Pelangi", "penulis": "Andrea Hirata", "status": "Tersedia"},
    {"judul": "Bumi", "penulis": "Tere Liye", "status": "Tersedia"},
    {"judul": "Dilan 1990", "penulis": "Pidi Baiq", "status": "Tersedia"},
    {"judul": "Hujan", "penulis": "Tere Liye", "status": "Tersedia"},
    {"judul": "Sang Pemimpi", "penulis": "Andrea Hirata", "status": "Tersedia"},
    {"judul": "Rumah Untuk Alie", "penulis": "Dee Lestari", "status": "Tersedia"},
    {"judul": "Negeri 5 Menara", "penulis": "Ahmad Fuadi", "status": "Tersedia"},
    {"judul": "Perahu Kertas", "penulis": "Dee Lestari", "status": "Tersedia"},
    {"judul": "Rindu", "penulis": "Tere Liye", "status": "Tersedia"},
    {"judul": "Bidadari Surga", "penulis": "Tere Liye", "status": "Tersedia"},
    {"judul": "Bandung After Rain", "penulis": "Wulan Nur Amalia", "status": "Tersedia"},
    {"judul": "Bandung Menjelang Pagi", "penulis": "Brian Khrisna", "status": "Tersedia"},
    {"judul": "Seporsi Mie Ayam Sebelum Mati", "penulis": "Brian Khrisna", "status": "Tersedia"},
    {"judul": "Tentang Kamu", "penulis": "Tere Liye", "status": "Tersedia"},

]


# 1. FUNGSI MENCARI BUKU
def cari_buku(kata_kunci):
    for i in range(len(daftar_buku)):
        if kata_kunci.isdigit():
            if i + 1 == int(kata_kunci):
                return i

        if daftar_buku[i]["judul"].lower() == kata_kunci.lower():
            return i

    return -1


# 2. FUNGSI MENAMBAH BUKU
def tambah_buku():
    if len(daftar_buku) >= MAX_BUKU:
        print("Kapasitas buku penuh!")
        return

    judul = input("Masukkan judul buku: ")
    penulis = input("Masukkan nama penulis: ")

    if judul.strip() == "" or penulis.strip() == "":
        print("Data tidak boleh kosong!")
        return

    buku = {
        "judul": judul,
        "penulis": penulis,
        "status": "Tersedia"
    }

    daftar_buku.append(buku)
    print("Buku berhasil ditambahkan!")


# 3. FUNGSI MENAMPILKAN BUKU
def tampilkan_buku():
    if len(daftar_buku) == 0:
        print("Belum ada data buku.")
        return

    print("\n=== DAFTAR BUKU ===")

    for i in range(len(daftar_buku)):
        print("\nNomor:", i + 1)
        print("Judul:", daftar_buku[i]["judul"])
        print("Penulis:", daftar_buku[i]["penulis"])
        print("Status:", daftar_buku[i]["status"])


# 4. FUNGSI MENGUBAH BUKU
def ubah_buku():
    kata_kunci = input("Masukkan nomor atau judul buku: ")
    indeks = cari_buku(kata_kunci)

    if indeks == -1:
        print("Buku tidak ditemukan!")
        return

    judul = input("Masukkan judul baru: ")
    penulis = input("Masukkan penulis baru: ")

    if judul.strip() == "" or penulis.strip() == "":
        print("Data tidak boleh kosong!")
        return

    daftar_buku[indeks]["judul"] = judul
    daftar_buku[indeks]["penulis"] = penulis

    print("Data buku berhasil diubah!")


# 5. FUNGSI MENGHAPUS BUKU
def hapus_buku():
    kata_kunci = input("Masukkan nomor atau judul buku: ")
    indeks = cari_buku(kata_kunci)

    if indeks == -1:
        print("Buku tidak ditemukan!")
        return

    if daftar_buku[indeks]["status"] == "Dipinjam":
        print("Buku sedang dipinjam, tidak dapat dihapus!")
        return

    daftar_buku.pop(indeks)
    print("Buku berhasil dihapus!")


# 6. FUNGSI PEMINJAMAN BUKU
def peminjaman_buku():
    kata_kunci = input("Masukkan nomor atau judul buku: ")
    indeks = cari_buku(kata_kunci)

    if indeks == -1:
        print("Buku tidak ditemukan!")
        return

    if daftar_buku[indeks]["status"] == "Dipinjam":
        print("Buku sedang dipinjam!")
        return

    daftar_buku[indeks]["status"] = "Dipinjam"
    print("Peminjaman berhasil!")


# 7. FUNGSI PENGEMBALIAN BUKU
def pengembalian_buku():
    kata_kunci = input("Masukkan nomor atau judul buku: ")
    indeks = cari_buku(kata_kunci)

    if indeks == -1:
        print("Buku tidak ditemukan!")
        return

    if daftar_buku[indeks]["status"] == "Tersedia":
        print("Buku tidak sedang dipinjam!")
        return

    daftar_buku[indeks]["status"] = "Tersedia"
    print("Buku berhasil dikembalikan!")


# 8. FUNGSI MENU UTAMA
def menu_utama():
    while True:
        print("\n==============================")
        print("     APLIKASI PERPUSTAKAAN")
        print("==============================")
        print("1. Tambah Buku")
        print("2. Tampilkan Buku")
        print("3. Ubah Buku")
        print("4. Hapus Buku")
        print("5. Peminjaman Buku")
        print("6. Pengembalian Buku")
        print("7. Keluar")
        print("==============================")

        pilihan = input("Pilih menu (1-7): ")

        if pilihan == "1":
            tambah_buku()

        elif pilihan == "2":
            tampilkan_buku()

        elif pilihan == "3":
            ubah_buku()

        elif pilihan == "4":
            hapus_buku()

        elif pilihan == "5":
            peminjaman_buku()

        elif pilihan == "6":
            pengembalian_buku()

        elif pilihan == "7":
            print("Terima kasih telah menggunakan aplikasi!")
            break

        else:
            print("Pilihan tidak valid!")


# 9. MENJALANKAN PROGRAM
menu_utama()
