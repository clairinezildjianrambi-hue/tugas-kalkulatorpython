
## 1. Pendahuluan

Kalkulator Sederhana Python merupakan aplikasi yang dikembangkan menggunakan bahasa pemrograman Python untuk membantu pengguna melakukan perhitungan matematika dasar.

Aplikasi ini menyediakan operasi penjumlahan, pengurangan, perkalian, dan pembagian. Program memiliki dua versi penggunaan, yaitu melalui Terminal dan Graphical User Interface (GUI).

Tujuan pembuatan aplikasi ini adalah menerapkan konsep dasar pemrograman Python serta mengembangkan kemampuan dalam membuat aplikasi sederhana yang mudah digunakan. Pengembangan aplikasi ini juga menjadi sarana bagi anggota kelompok untuk mempelajari dasar pemrograman dan kolaborasi menggunakan GitHub.


## 2. Fitur Program
- Penjumlahan (+)
- Pengurangan (-)
- Perkalian (*)
- Pembagian (/)
- Validasi input angka dan operator.
- Penanganan pembagian dengan nol.
- Menampilkan riwayat perhitungan.
- Tampilan kalkulator menggunakan Tkinter (GUI).

## 3. Struktur File
- `main.py` : Program utama kalkulator berbasis Terminal.
- `operations.py` : Mengatur proses operasi matematika.
- `validation.py` : Memvalidasi input pengguna.
- `history.py` : Menyimpan dan menampilkan riwayat perhitungan.
- `gui.py` : Menampilkan kalkulator dengan antarmuka grafis (GUI).
- `README.md` : Dokumentasi proyek.

## 4. Cara Menjalankan Program

### A. Versi Terminal
1. Buka folder proyek menggunakan Visual Studio Code.
2. Buka Terminal.
3. Jalankan perintah:

```bash
python main.py
```

### B. Versi GUI
1. Buka folder proyek menggunakan Visual Studio Code.
2. Buka Terminal.
3. Jalankan perintah:

```bash
python gui.py
```

## 5. Teknologi yang Digunakan
- Python
- Visual Studio Code
- Git
- GitHub
- Tkinter

## 6. Tujuan Proyek
Proyek ini dibuat untuk menerapkan pemrograman Python, penggunaan fungsi, pembagian modul program, validasi input, serta kolaborasi menggunakan Git dan GitHub.

## 7. Repository
GitHub: https://github.com/clairinezildjianrambi-hue/tugas-kalkulatorpython



## 3. Struktur File

Repository ini memiliki beberapa file dengan fungsi masing-masing:

| Nama File | Fungsi |
|---|---|
| main.py | Menjalankan kalkulator melalui Terminal |
| gui.py | Menampilkan aplikasi kalkulator berbasis GUI |
| operations.py | Mengatur operasi matematika |
| validation.py | Memeriksa input angka dan operator |
| history.py | Menyimpan dan menampilkan riwayat perhitungan |
| README.md | Berisi dokumentasi program |

## 4. Panduan Instalasi

Sebelum menjalankan program, pastikan Python sudah terinstal di komputer.

Langkah instalasi:

1. Buka repository GitHub.
2. Klik tombol Code.
3. Pilih Download ZIP.
4. Ekstrak file ZIP yang sudah diunduh.
5. Buka folder proyek menggunakan Visual Studio Code.

Alternatifnya, repository dapat diunduh melalui terminal menggunakan perintah:

git clone https://github.com/clairinezildjianrambi-hue/tugas-kalkulatorpython.git

## 5. Panduan Menjalankan Program

Program memiliki dua cara penggunaan:

**A. Melalui Terminal**

Jalankan perintah:

python main.py

**B. Melalui GUI**

Jalankan perintah:

python gui.py

Pastikan Python sudah terinstal sebelum menjalankan program.



## 6. Dokumentasi Teknis

Program Kalkulator Sederhana Python dibuat menggunakan bahasa pemrograman Python dan terdiri dari beberapa komponen yang saling terhubung.

Penjelasan komponen program:

- main.py: Menjalankan kalkulator melalui Terminal.
- gui.py: Menampilkan kalkulator dengan tampilan grafis (GUI).
- operations.py: Menangani proses perhitungan matematika.
- validation.py: Melakukan validasi input pengguna.
- history.py: Mengelola riwayat perhitungan.

### Alur Kerja Program

1. Pengguna membuka aplikasi kalkulator.
2. Pengguna memasukkan angka pertama.
3. Pengguna memilih operasi matematika.
4. Pengguna memasukkan angka kedua.
5. Program memvalidasi input.
6. Program melakukan perhitungan.
7. Hasil perhitungan ditampilkan.
8. Riwayat perhitungan disimpan.

### Flowchart Program

```mermaid
flowchart TD
    A([Mulai]) --> B[Menjalankan Kalkulator]
    B --> C[Memasukkan Angka Pertama]
    C --> D[Memilih Operasi]
    D --> E[Memasukkan Angka Kedua]
    E --> F[Validasi Input]
    F --> G{Input Valid?}
    G -->|Tidak| C
    G -->|Ya| H[Melakukan Perhitungan]
    H --> I[Menampilkan Hasil]
    I --> J[Menyimpan Riwayat]
    J --> K([Selesai])
```




## 7. Daftar Kontributor

Proyek ini dikerjakan oleh empat anggota kelompok dengan pembagian tugas sebagai berikut:

| No. | Nama Anggota | NIM | Username GitHub |
|---|---|---|---|
| 1 | Clairine Zildjian Rambi | 260211060022 | clairinezildjianrambi-hue |
| 2 | Theophillia Gahetto | 260211060015 | theophilliagahetto026-netizen |
| 3 | Michella Julia Kasih Nona Lumansik | 260211060126 | michellalumansik026-sudo |
| 4 | Dea Yemima Tombuku | 2602110600 | yemimatombuku-cloud |

## 8. Penutup

Melalui proyek Kalkulator Sederhana Python ini, kami mempelajari penerapan bahasa pemrograman Python dan penggunaan GitHub dalam pengembangan proyek secara berkelompok.

Kami juga memperoleh pengalaman dalam menggunakan repository, branch, commit, pull request, merge, serta menyelesaikan konflik.


## 6. Panduan Menjalankan Program

Aplikasi kalkulator ini dapat dijalankan melalui dua mode, yaitu Terminal dan GUI.

### A. Menjalankan melalui Terminal

1. Buka folder repository di Visual Studio Code.
2. Buka Terminal.
3. Ketik perintah:

   python main.py

4. Tekan Enter.
5. Ikuti instruksi yang ditampilkan untuk melakukan perhitungan.

### B. Menjalankan melalui GUI

1. Buka Terminal di Visual Studio Code.
2. Ketik perintah:

   python gui.py

3. Tekan Enter.
4. Jendela kalkulator akan terbuka.
5. Gunakan tombol kalkulator untuk melakukan perhitungan.

## 7. Dokumentasi Teknis

Program ini dikembangkan menggunakan bahasa pemrograman Python.

| File | Fungsi |
|---|---|
| main.py | Program kalkulator berbasis Terminal |
| gui.py | Tampilan kalkulator berbasis GUI |
| operations.py | Operasi matematika |
| validation.py | Validasi input pengguna |
| history.py | Pengelolaan riwayat perhitungan |

### Teknologi yang Digunakan

- Python sebagai bahasa pemrograman.
- Tkinter untuk antarmuka GUI.
- Git dan GitHub untuk kolaborasi kelompok.

### Alur Kerja Program

1. Pengguna membuka aplikasi.
2. Pengguna memasukkan angka.
3. Pengguna memilih operasi matematika.
4. Program memvalidasi input.
5. Program melakukan perhitungan.
6. Hasil ditampilkan kepada pengguna.
7. Riwayat perhitungan disimpan atau diperbarui.
