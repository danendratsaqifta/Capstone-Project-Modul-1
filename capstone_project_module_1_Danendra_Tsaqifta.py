# =========================================================================
# CAPSTONE PROJECT MODUL 1 - PURWADHIKA DIGITAL TECHNOLOGY SCHOOL
# -------------------------------------------------------------------------
# Nama       : Danendra Tsaqifta Valerian Firjatullah
# Case Study : Gudang (Data Stok Barang)
# Fitur      : CRUD (Create, Read, Update, Delete)
# =========================================================================

# 1. DATA COLLECTION (Minimal 5 kolom & 1 kolom unik) [cite: 10, 53]
# Kolom: ID (Unik), Nama, Kategori, Stok, Harga
daftar_barang = [
    {"id": "BRG001", "nama": "Monitor", "kategori": "Elektronik", "stok": 10, "harga": 1500000},
    {"id": "BRG002", "nama": "Keyboard", "kategori": "Aksesoris", "stok": 25, "harga": 250000},
    {"id": "BRG003", "nama": "Mouse", "kategori": "Aksesoris", "stok": 50, "harga": 100000}
]

# 2. FITUR READ (Menampilkan Data) [cite: 23, 24]
def tampilkan_tabel(data):
    print("\n" + "="*65)
    print(f"{'ID':<8} | {'Nama Barang':<15} | {'Kategori':<12} | {'Stok':<6} | {'Harga':<10}")
    print("-" * 65)
    for barang in data:
        print(f"{barang['id']:<8} | {barang['nama']:<15} | {barang['kategori']:<12} | {barang['stok']:<6} | Rp {barang['harga']}")
    print("="*65)

def menu_read():
    while True:
        print("\n--- Menu Tampilkan Barang ---")
        print("1. Tampilkan Seluruh Stok")
        print("2. Cari Barang Berdasarkan ID")
        print("3. Kembali ke Menu Utama")
        pilihan = input("Pilih sub-menu (1-3): ")
        
        if pilihan == '1':
            if not daftar_barang:
                print("\n[Info] Gudang kosong.")
            else:
                tampilkan_tabel(daftar_barang)
        elif pilihan == '2':
            id_cari = input("Masukkan ID Barang: ").upper()
            hasil = [b for b in daftar_barang if b['id'] == id_cari]
            if hasil:
                tampilkan_tabel(hasil)
            else:
                print(f"\n[Error] ID {id_cari} tidak ditemukan.")
        elif pilihan == '3':
            break
        else:
            print("\n[Warning] Pilihan tidak valid.")

# 3. FITUR CREATE (Menambah Data) [cite: 21, 22]
def menu_create():
    while True:
        print("\n--- Menu Tambah Barang ---")
        id_baru = input("Masukkan ID Barang Baru: ").upper()
        
        # Validasi ID Unik [cite: 10]
        if any(b['id'] == id_baru for b in daftar_barang):
            print(f"\n[Error] ID {id_baru} sudah ada di sistem!")
            continue
            
        nama = input("Masukkan Nama Barang: ")
        kategori = input("Masukkan Kategori: ")
        try:
            stok = int(input("Masukkan Stok: "))
            harga = int(input("Masukkan Harga: "))
        except ValueError:
            print("\n[Error] Stok dan Harga harus angka!")
            continue
            
        confirm = input(f"Simpan barang {nama}? (Y/N): ").lower()
        if confirm == 'y':
            daftar_barang.append({
                "id": id_baru, "nama": nama, "kategori": kategori, "stok": stok, "harga": harga
            })
            print("\n[Sukses] Data tersimpan.")
            break
        else:
            print("\n[Info] Batal menyimpan.")
            break

# 4. FITUR UPDATE (Mengubah Data) [cite: 25, 26]
def menu_update():
    while True:
        print("\n--- Menu Ubah Data Barang ---")
        id_upd = input("Masukkan ID Barang yang ingin diubah: ").upper()
        
        barang_target = next((b for b in daftar_barang if b['id'] == id_upd), None)
        
        if not barang_target:
            print("\n[Error] ID tidak ditemukan.")
            break
            
        print(f"\nData saat ini: {barang_target}")
        print("1. Ubah Nama | 2. Ubah Stok | 3. Ubah Harga | 4. Batal")
        pilihan = input("Pilih kolom (1-4): ")
        
        if pilihan == '1':
            new_val = input("Nama baru: ")
            key = 'nama'
        elif pilihan == '2':
            new_val = int(input("Stok baru: "))
            key = 'stok'
        elif pilihan == '3':
            new_val = int(input("Harga baru: "))
            key = 'harga'
        else:
            break
            
        confirm = input("Konfirmasi perubahan? (Y/N): ").lower()
        if confirm == 'y':
            barang_target[key] = new_val
            print("\n[Sukses] Data diperbarui.")
            break

# 5. FITUR DELETE (Menghapus Data) [cite: 27, 28]
def menu_delete():
    while True:
        print("\n--- Menu Hapus Barang ---")
        id_del = input("Masukkan ID Barang yang akan dihapus: ").upper()
        
        global daftar_barang
        idx = next((i for i, b in enumerate(daftar_barang) if b['id'] == id_del), -1)
        
        if idx == -1:
            print("\n[Error] ID tidak ditemukan.")
            break
            
        confirm = input(f"Hapus {daftar_barang[idx]['nama']} permanen? (Y/N): ").lower()
        if confirm == 'y':
            del daftar_barang[idx]
            print("\n[Sukses] Data dihapus.")
            break
        else:
            print("\n[Info] Batal menghapus.")
            break

# 6. MENU UTAMA (Integrasi Sistem) [cite: 29, 30, 51]
def main_menu():
    while True:
        print("\n" + "="*30)
        print("   SISTEM MANAJEMEN GUDANG")
        print("="*30)
        print("1. Tampilkan Data (Read)")
        print("2. Tambah Barang (Create)")
        print("3. Ubah Data (Update)")
        print("4. Hapus Data (Delete)")
        print("5. Keluar")
        
        opsi = input("\nMasukkan pilihan menu (1-5): ")
        
        if opsi == '1':
            menu_read()
        elif opsi == '2':
            menu_create()
        elif opsi == '3':
            menu_update()
        elif opsi == '4':
            menu_delete()
        elif opsi == '5':
            print("\nSampai jumpa!")
            break
        else:
            print("\n[Warning] Menu tidak tersedia.")

# Menjalankan Program [cite: 52]
if __name__ == "__main__":
    main_menu()