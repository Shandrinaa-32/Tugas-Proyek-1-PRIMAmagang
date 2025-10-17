#ini tugas ke-5
class Produk:
    def __init__(self, nama, harga, stok):
        self.nama = nama
        self.harga = harga
        self.stok = stok

    def tampilkan_info(self):
        print(f"Produk: {self.nama}, Harga: Rp{self.harga}, Stok: {self.stok}")

    def beli(self, jumlah):
        # KONDISIONAL (if): Cek apakah stoknya cukup
        if self.stok >= jumlah:
            self.stok -= jumlah  # Kurangi stok
            total_harga = self.harga * jumlah
            print(f"\n--- Transaksi Berhasil ---")
            print(f"Anda membeli {self.nama} sebanyak {jumlah} buah.")
            print(f"Total bayar: Rp{total_harga}")
            print(f"--------------------------")
        else:
            # Jika stok tidak cukup
            print(f"\n--- Transaksi Gagal ---")
            print(f"Maaf, stok {self.nama} tidak cukup. Sisa stok: {self.stok}")
            print(f"-----------------------")

