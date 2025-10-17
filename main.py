# Ini adalah awal dari file main.py

# 1. Mengimpor class Produk dari file produk.py
from produk import Produk

# 2. Membuat beberapa objek produk dan menyimpannya di DICTIONARY
# Key-nya adalah kode produk, value-nya adalah objek Produk.
daftar_produk = {
    "A01": Produk(nama="Teh Kotak", harga=3000, stok=30),
    "A02": Produk(nama="Kopi Aren", harga=5000, stok=15),
    "B01": Produk(nama="Rinso Cair", harga=1000, stok=25)
}
# Lanjutan file main.py...

# 3. LOOPING utama untuk menu kasir
while True:
    print("\n===== Program Kasir Sederhana =====")
    print("1. Tampilkan Semua Produk")
    print("2. Beli Produk")
    print("3. Keluar")

    # 4. Meminta INPUT dari user
    pilihan = input("Masukkan pilihan Anda (1/2/3): ")

    # Logika menu akan kita tulis di sini...
    # Lanjutan file main.py di dalam loop while...

    if pilihan == '1':
        print("\n--- Daftar Produk Tersedia ---")
        # Menggunakan loop FOR untuk menampilkan semua produk
        for kode, produk_obj in daftar_produk.items():
            print(f"Kode: {kode}", end=", ")
            produk_obj.tampilkan_info()

    elif pilihan == '2':
        # ERROR HANDLING dengan try-except
        try:
            kode_produk = input("Masukkan Kode Produk yang akan dibeli: ").upper()

            # Cek jika kode ada di dictionary
            if kode_produk in daftar_produk:
                jumlah_beli = int(input("Masukkan jumlah yang akan dibeli: "))

                # Memanggil method beli dari objek yang dipilih
                daftar_produk[kode_produk].beli(jumlah_beli)
            else:
                print("Error: Kode produk tidak ditemukan.")

        except ValueError:
            # Jika user memasukkan huruf saat diminta jumlah
            print("Error: Jumlah beli harus berupa angka.")
        except Exception as e:
            # Menangkap error lain yang mungkin terjadi
            print(f"Terjadi kesalahan: {e}")

    elif pilihan == '3':
        print("Terima kasih telah menggunakan program ini. Sampai jumpa!")
        break  # Menghentikan loop while

    else:
        print("Pilihan tidak valid. Silakan masukkan 1, 2, atau 3.")
