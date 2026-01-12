# ==================== FILE: mahasiswa_data.py ====================
class Mahasiswa:
    """Class untuk menyimpan data mahasiswa"""
    
    def __init__(self, nim, nama, prodi, ipk):
        self.nim = nim
        self.nama = nama
        self.prodi = prodi
        self.ipk = ipk
    
    def to_dict(self):
        """Mengembalikan data mahasiswa dalam bentuk dictionary"""
        return {
            'NIM': self.nim,
            'Nama': self.nama,
            'Prodi': self.prodi,
            'IPK': self.ipk
        }


class DataMahasiswa:
    """Class untuk mengelola kumpulan data mahasiswa"""
    
    def __init__(self):
        self.daftar_mahasiswa = []
    
    def tambah_mahasiswa(self, mahasiswa):
        """Menambahkan mahasiswa baru ke dalam daftar"""
        self.daftar_mahasiswa.append(mahasiswa)
    
    def hapus_mahasiswa(self, nim):
        """Menghapus mahasiswa berdasarkan NIM"""
        for i, mhs in enumerate(self.daftar_mahasiswa):
            if mhs.nim == nim:
                return self.daftar_mahasiswa.pop(i)
        return None
    
    def get_semua_mahasiswa(self):
        """Mengembalikan semua data mahasiswa"""
        return [mhs.to_dict() for mhs in self.daftar_mahasiswa]
    
    def cari_mahasiswa(self, nim):
        """Mencari mahasiswa berdasarkan NIM"""
        for mhs in self.daftar_mahasiswa:
            if mhs.nim == nim:
                return mhs
        return None
    
    def jumlah_mahasiswa(self):
        """Mengembalikan jumlah mahasiswa"""
        return len(self.daftar_mahasiswa)
    
    def ipk_tertinggi(self):
        """Mengembalikan IPK tertinggi"""
        if not self.daftar_mahasiswa:
            return 0
        return max(mhs.ipk for mhs in self.daftar_mahasiswa)
    
    def ipk_terendah(self):
        """Mengembalikan IPK terendah"""
        if not self.daftar_mahasiswa:
            return 0
        return min(mhs.ipk for mhs in self.daftar_mahasiswa)
    
    def rata_rata_ipk(self):
        """Mengembalikan rata-rata IPK"""
        if not self.daftar_mahasiswa:
            return 0
        total = sum(mhs.ipk for mhs in self.daftar_mahasiswa)
        return total / len(self.daftar_mahasiswa)


# ==================== FILE: mahasiswa_view.py ====================
class MahasiswaView:
    """Class untuk menangani tampilan program"""
    
    @staticmethod
    def tampilkan_menu():
        """Menampilkan menu utama"""
        print("\n" + "="*50)
        print("SISTEM MANAJEMEN DATA MAHASISWA")
        print("="*50)
        print("1. Tambah Mahasiswa")
        print("2. Lihat Semua Mahasiswa")
        print("3. Cari Mahasiswa")
        print("4. Hapus Mahasiswa")
        print("5. Statistik")
        print("6. Keluar")
        print("-"*50)
    
    @staticmethod
    def tampilkan_mahasiswa(data_mahasiswa):
        """Menampilkan data mahasiswa dalam bentuk tabel"""
        if not data_mahasiswa:
            print("\nTidak ada data mahasiswa.")
            return
        
        # Header tabel
        print("\n" + "="*70)
        print(f"{'NIM':<15} {'Nama':<25} {'Program Studi':<20} {'IPK':<5}")
        print("-"*70)
        
        # Data mahasiswa
        for mhs in data_mahasiswa:
            print(f"{mhs['NIM']:<15} {mhs['Nama']:<25} {mhs['Prodi']:<20} {mhs['IPK']:<5.2f}")
        
        print("="*70)
    
    @staticmethod
    def tampilkan_statistik(jumlah, ipk_tinggi, ipk_rendah, rata_rata):
        """Menampilkan statistik data mahasiswa"""
        print("\n" + "="*40)
        print("STATISTIK DATA MAHASISWA")
        print("="*40)
        print(f"Jumlah Mahasiswa   : {jumlah}")
        print(f"IPK Tertinggi      : {ipk_tinggi:.2f}")
        print(f"IPK Terendah       : {ipk_rendah:.2f}")
        print(f"Rata-rata IPK      : {rata_rata:.2f}")
        print("="*40)
    
    @staticmethod
    def tampilkan_mahasiswa_detail(mahasiswa):
        """Menampilkan detail mahasiswa"""
        if mahasiswa:
            print("\n" + "="*40)
            print("DETAIL MAHASISWA")
            print("="*40)
            print(f"NIM           : {mahasiswa.nim}")
            print(f"Nama          : {mahasiswa.nama}")
            print(f"Program Studi : {mahasiswa.prodi}")
            print(f"IPK           : {mahasiswa.ipk:.2f}")
            print("="*40)
        else:
            print("\nMahasiswa tidak ditemukan.")
    
    @staticmethod
    def input_mahasiswa():
        """Meminta input data mahasiswa dari pengguna"""
        print("\n" + "-"*40)
        print("INPUT DATA MAHASISWA")
        print("-"*40)
        
        nim = input("NIM           : ").strip()
        nama = input("Nama          : ").strip()
        prodi = input("Program Studi : ").strip()
        
        # Validasi IPK
        while True:
            try:
                ipk = float(input("IPK (0.0-4.0)  : "))
                if ipk < 0.0 or ipk > 4.0:
                    print("IPK harus antara 0.0 dan 4.0. Silakan coba lagi.")
                else:
                    break
            except ValueError:
                print("Input tidak valid. Harap masukkan angka.")
        
        return nim, nama, prodi, ipk
    
    @staticmethod
    def input_nim():
        """Meminta input NIM dari pengguna"""
        return input("Masukkan NIM mahasiswa: ").strip()
    
    @staticmethod
    def tampilkan_pesan(pesan):
        """Menampilkan pesan"""
        print(f"\n{pesan}")


# ==================== FILE: mahasiswa_process.py ====================
class MahasiswaProcess:
    """Class untuk menangani proses bisnis program"""
    
    def __init__(self, data_mahasiswa, view):
        self.data_mahasiswa = data_mahasiswa
        self.view = view
    
    def proses_tambah_mahasiswa(self):
        """Memproses penambahan mahasiswa baru"""
        try:
            nim, nama, prodi, ipk = self.view.input_mahasiswa()
            
            # Validasi input tidak kosong
            if not nim or not nama or not prodi:
                raise ValueError("Semua field harus diisi.")
            
            # Cek apakah NIM sudah ada
            if self.data_mahasiswa.cari_mahasiswa(nim):
                raise ValueError(f"NIM {nim} sudah terdaftar.")
            
            # Buat objek mahasiswa baru
            mahasiswa_baru = Mahasiswa(nim, nama, prodi, ipk)
            self.data_mahasiswa.tambah_mahasiswa(mahasiswa_baru)
            
            self.view.tampilkan_pesan(f"Mahasiswa {nama} berhasil ditambahkan.")
            
        except ValueError as e:
            self.view.tampilkan_pesan(f"Error: {str(e)}")
        except Exception as e:
            self.view.tampilkan_pesan(f"Terjadi kesalahan: {str(e)}")
    
    def proses_lihat_semua(self):
        """Memproses penampilan semua data mahasiswa"""
        data = self.data_mahasiswa.get_semua_mahasiswa()
        self.view.tampilkan_mahasiswa(data)
        
        if data:
            self.view.tampilkan_pesan(f"Total {len(data)} mahasiswa ditemukan.")
    
    def proses_cari_mahasiswa(self):
        """Memproses pencarian mahasiswa berdasarkan NIM"""
        nim = self.view.input_nim()
        mahasiswa = self.data_mahasiswa.cari_mahasiswa(nim)
        self.view.tampilkan_mahasiswa_detail(mahasiswa)
    
    def proses_hapus_mahasiswa(self):
        """Memproses penghapusan mahasiswa berdasarkan NIM"""
        nim = self.view.input_nim()
        mahasiswa = self.data_mahasiswa.hapus_mahasiswa(nim)
        
        if mahasiswa:
            self.view.tampilkan_pesan(f"Mahasiswa {mahasiswa.nama} berhasil dihapus.")
        else:
            self.view.tampilkan_pesan(f"Mahasiswa dengan NIM {nim} tidak ditemukan.")
    
    def proses_statistik(self):
        """Memproses dan menampilkan statistik data mahasiswa"""
        jumlah = self.data_mahasiswa.jumlah_mahasiswa()
        ipk_tinggi = self.data_mahasiswa.ipk_tertinggi()
        ipk_rendah = self.data_mahasiswa.ipk_terendah()
        rata_rata = self.data_mahasiswa.rata_rata_ipk()
        
        self.view.tampilkan_statistik(jumlah, ipk_tinggi, ipk_rendah, rata_rata)


# ==================== FILE: main.py ====================
def main():
    """Fungsi utama program"""
    from mahasiswa_data import DataMahasiswa
    from mahasiswa_view import MahasiswaView
    from mahasiswa_process import MahasiswaProcess
    
    # Inisialisasi komponen
    data = DataMahasiswa()
    view = MahasiswaView()
    process = MahasiswaProcess(data, view)
    
    # Menambahkan beberapa data contoh
    contoh_mahasiswa = [
        Mahasiswa("230001", "Andi Wijaya", "Informatika", 3.75),
        Mahasiswa("230002", "Budi Santoso", "Sistem Informasi", 3.50),
        Mahasiswa("230003", "Citra Lestari", "Teknik Komputer", 3.80),
        Mahasiswa("230004", "Dewi Anggraini", "Informatika", 3.25),
    ]
    
    for mhs in contoh_mahasiswa:
        data.tambah_mahasiswa(mhs)
    
    # Loop utama program
    while True:
        view.tampilkan_menu()
        
        try:
            pilihan = input("Pilih menu (1-6): ").strip()
            
            if pilihan == "1":
                process.proses_tambah_mahasiswa()
            elif pilihan == "2":
                process.proses_lihat_semua()
            elif pilihan == "3":
                process.proses_cari_mahasiswa()
            elif pilihan == "4":
                process.proses_hapus_mahasiswa()
            elif pilihan == "5":
                process.proses_statistik()
            elif pilihan == "6":
                print("\nTerima kasih telah menggunakan program ini.")
                print("Program selesai.")
                break
            else:
                print("\nPilihan tidak valid. Silakan pilih 1-6.")
        
        except KeyboardInterrupt:
            print("\n\nProgram dihentikan oleh pengguna.")
            break
        except Exception as e:
            print(f"\nTerjadi kesalahan: {str(e)}")


if __name__ == "__main__":
    main()