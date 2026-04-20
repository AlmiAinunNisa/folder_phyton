"""
PROGRAM KERANGKA (BELUM SELESAI)
Mahasiswa diminta melengkapi algoritma & struktur data
(Boleh menggunakan: Stack / Queue / Dequeue / Kombinasi)
"""

# ==============================================
# BAGIAN 1 — STRUKTUR DATA (PILIH / BUAT SENDIRI)
# ==============================================

class StrukturData:
    def __init__(self):
        self.data = []

    def tambah(self, item, vip=False):
        if vip:
            self.data.insert(0,item)
        else:
            self.data.append(item)

    def ambil(self):
        if len(self.data)>0:
            return self.data.pop(0)
        return none

    def kosong(self):
        return len(self.data) == 0


# =========================================
# BAGIAN 2 — MANAJEMEN PESANAN
# =========================================

class SistemRestoran:
    def __init__(self):
        self.antrian = StrukturData()
        self.riwayat = [] 

    def tambah_pelanggan(self, nama, tipe):
        tipe = tipe.lower()

        if tipe not in ["normal", "vip"]:
            print ("tipe tidak valid!")
            return
        data = {"nama": nama, "tipe" :  tipe}

        if tipe == "vip":
            self.antrian.tambah(data, True)

        self.riwayat.append(data)
        print(f"{nama} masuk antrian ({tipe})")
        
    def batalkan_pesanan(self):
        if len(self.riwayat) == 0:
            print("tidak ada pesanan untuk dibatalkan")
            return
        terakhir = self.riwayat.pop()

        if terakhir in self.antrian.data:
            self.antrian.data.remove(terakhir)

        print(f"pesanan {terakhir ['nama']} dibatalkan")
        
    def proses_dapur(self):
        if self.antrian.kosong():
            print("antrian kosong, tidak ada yang diproses")
            return
        pelanggan= self.antrian.ambil()

        if pelanggan is not None:
            print(f"memproses pesanan: {pelanggan['nama']} ({pelanggan['tipe']})")
        else:
            print("terjadi kesalahan saat mengambil data")
    def tampilkan_antrian(self):
       if self.antrian.kosong():
           print("antrian kosong")
       else:
           print("\n=== ANTRIAN ===")
           for i, p in enumerate(self.antrian.data,1):
               print(f"{i}. {p['nama']} ({p['tipe']})")
# =========================================
# BAGIAN 3 — SIMULASI / MENU PROGRAM
# =========================================

def menu():
    sistem = SistemRestoran()

    while True:
        print("\n=== SISTEM RESTORAN ===")
        print("1. Tambah Pelanggan")
        print("2. Proses Pesanan")
        print("3. Batalkan Pesanan (Undo)")
        print("4. Lihat Antrian")
        print("0. Keluar")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            nama = input("Nama pelanggan: ")
            tipe = input("Tipe (normal/vip):")
            sistem.tambah_pelanggan(nama, tipe)

            if tipe not in ["normal", "vip"]:
                print("tipe tidak valid!")
            else:
                sistem.tambah_pelanggan(nama, tipe)

        elif pilihan == "2":
            sistem.proses_dapur()

        elif pilihan == "3":
            sistem.batalkan_pesanan()

        elif pilihan == "4":
            sistem.tampilkan_antrian()

        elif pilihan == "0":
            print("Program selesai")
            break

        else:
            print("Pilihan tidak valid")


# =========================================
# ENTRY POINT
# =========================================

if __name__ == "__main__":
    menu()
