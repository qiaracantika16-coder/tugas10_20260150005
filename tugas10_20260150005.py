
# Program Inventaris Toko Elektronik Maju Jaya

KATEGORI_BARANG = ("Laptop", "Smartphone", "Aksesoris", "Komponen")

data_barang = []
set_id_terdaftar = set()


# Fungsi Tambah Barang
def tambah_barang():
    print("\n=== TAMBAH BARANG ===")

    id_barang = input("Masukkan ID Barang: ").upper()

    if id_barang in set_id_terdaftar:
        print("Error: ID Barang sudah terdaftar!")
        return

    nama = input("Masukkan Nama Barang: ")

    while True:
        try:
            harga = int(input("Masukkan Harga Barang: "))
            if harga < 0:
                print("Harga tidak boleh negatif!")
                continue
            break
        except ValueError:
            print("Error: Harga harus berupa angka!")

    while True:
        try:
            stok = int(input("Masukkan Stok Barang: "))
            if stok < 0:
                print("Stok tidak boleh negatif!")
                continue
            break
        except ValueError:
            print("Error: Stok harus berupa angka!")

    print("\nKategori Barang:")
    for i, kategori in enumerate(KATEGORI_BARANG, 1):
        print(f"{i}. {kategori}")

    while True:
        try:
            pilihan_kategori = int(input("Pilih kategori (1-4): "))
            if 1 <= pilihan_kategori <= 4:
                kategori = KATEGORI_BARANG[pilihan_kategori - 1]
                break
            else:
                print("Pilihan kategori tidak valid!")
        except ValueError:
            print("Masukkan angka!")

    barang = {
        "id_barang": id_barang,
        "nama": nama,
        "harga": harga,
        "stok": stok,
        "kategori": kategori
    }

    data_barang.append(barang)
    set_id_terdaftar.add(id_barang)

    print("Barang berhasil ditambahkan!")


# Fungsi Lihat Semua Barang
def lihat_barang():
    print("\n=== DAFTAR INVENTARIS BARANG ===")

    if not data_barang:
        print("Belum ada barang dalam inventaris.")
        return

    print("-" * 100)
    print(f"{'ID':<12} {'Nama':<22} {'Harga':<18} {'Stok':<8} {'Kategori':<15} {'Status'}")
    print("-" * 100)

    for barang in data_barang:
        status = "Stok Menipis" if barang["stok"] < 3 else "Normal"

        print(
            f"{barang['id_barang']:<12} "
            f"{barang['nama']:<22} "
            f"{barang['harga']:<18} "
            f"{barang['stok']:<8} "
            f"{barang['kategori']:<15} "
            f"{status}"
        )

    print("-" * 100)


# Fungsi Hapus Barang
def hapus_barang():
    print("\n=== HAPUS BARANG ===")

    id_barang = input("Masukkan ID Barang yang ingin dihapus: ").upper()

    barang_ditemukan = None

    for barang in data_barang:
        if barang.get("id_barang") == id_barang:
            barang_ditemukan = barang
            break

    if barang_ditemukan is None:
        print("Barang tidak ditemukan")
    else:
        data_barang.remove(barang_ditemukan)
        set_id_terdaftar.discard(id_barang)
        print("Barang berhasil dihapus!")


# Fungsi Menu Utama
def menu_utama():
    while True:
        print("\n===== INVENTARIS TOKO MAJU JAYA =====")
        print("1. Tambah Barang")
        print("2. Lihat Semua Barang")
        print("3. Hapus Barang")
        print("4. Keluar")

        pilihan = input("Pilih menu (1-4): ")

        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            lihat_barang()
        elif pilihan == "3":
            hapus_barang()
        elif pilihan == "4":
            print("Terima kasih telah menggunakan program Inventaris Maju Jaya!")
            break
        else:
            print("Pilihan tidak valid! Silakan pilih menu 1-4.")


# Menjalankan Program
menu_utama()
