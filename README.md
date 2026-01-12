# README.md

```markdown
# Sistem Manajemen Data Mahasiswa

Program sederhana untuk mengelola data mahasiswa yang dibangun dengan konsep Object-Oriented Programming (OOP) dan modular design.

## 📋 Fitur Utama

1. **Tambah Mahasiswa** - Menambahkan data mahasiswa baru dengan validasi
2. **Lihat Semua Mahasiswa** - Menampilkan semua data dalam format tabel
3. **Cari Mahasiswa** - Mencari mahasiswa berdasarkan NIM
4. **Hapus Mahasiswa** - Menghapus data mahasiswa berdasarkan NIM
5. **Statistik** - Menampilkan statistik IPK (tertinggi, terendah, rata-rata)
6. **Keluar** - Keluar dari program

## 🏗️ Struktur Program

Program ini mengimplementasikan konsep **Separation of Concerns** dengan 3 layer utama:

### 1. **Layer Data** (`mahasiswa_data.py`)
- **Class `Mahasiswa`**: Model data untuk merepresentasikan satu mahasiswa
- **Class `DataMahasiswa`**: Repository untuk mengelola koleksi data mahasiswa

### 2. **Layer View** (`mahasiswa_view.py`)
- **Class `MahasiswaView`**: Menangani semua aspek tampilan dan input user

### 3. **Layer Process** (`mahasiswa_process.py`)
- **Class `MahasiswaProcess`**: Menangani logika bisnis dan alur program

### 4. **Main Program** (`main.py`)
- **Fungsi `main()`**: Entry point program yang mengkoordinasi semua komponen

## 📁 Struktur File

```
program_mahasiswa/
├── mahasiswa_data.py      # Class untuk data dan repository
├── mahasiswa_view.py      # Class untuk tampilan
├── mahasiswa_process.py   # Class untuk proses bisnis
├── main.py                # Program utama
└── README.md              # Dokumentasi ini
```

## 🚀 Cara Menjalankan

### Opsi 1: File Terpisah
Simpan masing-masing class di file terpisah sesuai struktur di atas, lalu jalankan:
```bash
python main.py
```

### Opsi 2: File Tunggal
Simpan semua kode dalam satu file `program_mahasiswa.py`, lalu jalankan:
```bash
python program_mahasiswa.py
```

## 🎯 Penjelasan Kode

### 1. **Class Mahasiswa (Data Model)**
```python
class Mahasiswa:
    def __init__(self, nim, nama, prodi, ipk):
        self.nim = nim
        self.nama = nama
        self.prodi = prodi
        self.ipk = ipk
    
    def to_dict(self):
        return {
            'NIM': self.nim,
            'Nama': self.nama,
            'Prodi': self.prodi,
            'IPK': self.ipk
        }
```
- **Fungsi**: Menyimpan data individual mahasiswa
- **Method `to_dict()`**: Konversi objek ke dictionary untuk tampilan tabel

### 2. **Class DataMahasiswa (Repository)**
```python
class DataMahasiswa:
    def __init__(self):
        self.daftar_mahasiswa = []
    
    def tambah_mahasiswa(self, mahasiswa):
        self.daftar_mahasiswa.append(mahasiswa)
    
    def hapus_mahasiswa(self, nim):
        # Mencari dan menghapus berdasarkan NIM
        for i, mhs in enumerate(self.daftar_mahasiswa):
            if mhs.nim == nim:
                return self.daftar_mahasiswa.pop(i)
        return None
```
- **Fungsi**: CRUD operations untuk data mahasiswa
- **Pola Design**: Repository Pattern

### 3. **Class MahasiswaView (View Layer)**
```python
class MahasiswaView:
    @staticmethod
    def tampilkan_mahasiswa(data_mahasiswa):
        # Header tabel
        print("\n" + "="*70)
        print(f"{'NIM':<15} {'Nama':<25} {'Program Studi':<20} {'IPK':<5}")
        print("-"*70)
        
        # Data mahasiswa
        for mhs in data_mahasiswa:
            print(f"{mhs['NIM']:<15} {mhs['Nama']:<25} {mhs['Prodi']:<20} {mhs['IPK']:<5.2f}")
```
- **Fungsi**: Semua tampilan dan input user
- **Konsep**: Presentation Layer yang terpisah dari logika bisnis

### 4. **Class MahasiswaProcess (Business Logic)**
```python
class MahasiswaProcess:
    def __init__(self, data_mahasiswa, view):
        self.data_mahasiswa = data_mahasiswa
        self.view = view
    
    def proses_tambah_mahasiswa(self):
        try:
            nim, nama, prodi, ipk = self.view.input_mahasiswa()
            
            # Validasi input
            if not nim or not nama or not prodi:
                raise ValueError("Semua field harus diisi.")
            
            # Validasi NIM unik
            if self.data_mahasiswa.cari_mahasiswa(nim):
                raise ValueError(f"NIM {nim} sudah terdaftar.")
```
- **Fungsi**: Menghubungkan view dengan data, berisi logika bisnis
- **Konsep**: Controller dalam pola MVC

### 5. **Main Program**
```python
def main():
    # Inisialisasi komponen
    data = DataMahasiswa()
    view = MahasiswaView()
    process = MahasiswaProcess(data, view)
    
    # Loop menu utama
    while True:
        view.tampilkan_menu()
        pilihan = input("Pilih menu (1-6): ").strip()
        
        if pilihan == "1":
            process.proses_tambah_mahasiswa()
        # ... menu lainnya
```
- **Fungsi**: Mengkoordinasi seluruh alur program
- **Pola**: Dependency Injection untuk loose coupling

## ✅ Validasi Input

Program memiliki beberapa validasi input:

1. **IPK**: Harus angka antara 0.0-4.0
   ```python
   if ipk < 0.0 or ipk > 4.0:
       print("IPK harus antara 0.0 dan 4.0.")
   ```

2. **Field Wajib**: Semua field harus diisi
   ```python
   if not nim or not nama or not prodi:
       raise ValueError("Semua field harus diisi.")
   ```

3. **NIM Unik**: Tidak boleh ada duplikat NIM
   ```python
   if self.data_mahasiswa.cari_mahasiswa(nim):
       raise ValueError(f"NIM {nim} sudah terdaftar.")
   ```

4. **Exception Handling**: Menangani input tidak valid
   ```python
   try:
       ipk = float(input("IPK (0.0-4.0): "))
   except ValueError:
       print("Input tidak valid. Harap masukkan angka.")
   ```

## 🎨 Tampilan Program

### Menu Utama
```
==================================================
SISTEM MANAJEMEN DATA MAHASISWA
==================================================
1. Tambah Mahasiswa
2. Lihat Semua Mahasiswa
3. Cari Mahasiswa
4. Hapus Mahasiswa
5. Statistik
6. Keluar
--------------------------------------------------
```

### Tabel Mahasiswa
```
======================================================================
NIM             Nama                     Program Studi       IPK
----------------------------------------------------------------------
230001          Andi Wijaya              Informatika         3.75
230002          Budi Santoso             Sistem Informasi    3.50
230003          Citra Lestari            Teknik Komputer     3.80
230004          Dewi Anggraini           Informatika         3.25
======================================================================
```

### Statistik
```
========================================
STATISTIK DATA MAHASISWA
========================================
Jumlah Mahasiswa   : 4
IPK Tertinggi      : 3.80
IPK Terendah       : 3.25
Rata-rata IPK      : 3.58
========================================
```

## 💡 Konsep OOP yang Diimplementasikan

1. **Encapsulation**: Data dan method dikemas dalam class
2. **Abstraction**: Detail implementasi disembunyikan
3. **Modularity**: Program terbagi menjadi modul terpisah
4. **Separation of Concerns**: Data, view, dan logic dipisahkan
5. **Reusability**: Class dapat digunakan ulang

## 🔧 Teknologi yang Digunakan

- **Python 3.x**: Bahasa pemrograman utama
- **Standard Library**: Tidak memerlukan library eksternal
- **Structured Programming**: Alur program yang terstruktur
- **Exception Handling**: Penanganan error yang baik

## 📝 Contoh Penggunaan

```python
# Program akan menampilkan menu
# Pilih 1 untuk tambah mahasiswa
# Masukkan data:
# NIM: 230005
# Nama: Rina Melati
# Program Studi: Teknik Elektro
# IPK: 3.60

# Data akan disimpan dan dapat dilihat dengan pilih menu 2
```

## 🎯 Tujuan Pembelajaran

Program ini dibuat untuk memenuhi tugas UAS dengan konsep:
1. **Modular Programming**: Memisahkan kode berdasarkan fungsi
2. **OOP Principles**: Menerapkan prinsip-prinsip OOP
3. **Input Validation**: Validasi input pengguna
4. **Table Display**: Menampilkan data dalam format tabel

## 👥 Kontribusi

Program ini dapat dikembangkan lebih lanjut dengan:
1. Menambahkan fitur edit data
2. Menyimpan data ke file/database
3. Menambahkan sorting dan filtering
4. Membuat GUI versi


https://youtu.be/BRymGq4N6G0




**Dibuat untuk memenuhi tugas UAS Bahasa Pemrograman**
```# UAS-Project
