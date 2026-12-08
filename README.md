# Proyek Kolaborasi Python – Kalkulator Sederhana

Program kalkulator berbasis terminal untuk operasi penjumlahan, pengurangan, perkalian, dan pembagian. Program juga menyimpan riwayat perhitungan selama program berjalan serta memvalidasi input pengguna.

## Anggota dan pembagian kontribusi
- Anggota 1 (Project Maintainer): `main.py`, repository, integrasi kode.
- Anggota 2: `operations.py`, fungsi operasi matematika.
- Anggota 3: `history.py`, fitur riwayat perhitungan.
- Anggota 4: `validation.py`, validasi input dan operator.

Ganti keterangan anggota dengan nama, NIM, dan akun GitHub anggota kelompok sebenarnya.

## Cara menjalankan
1. Pastikan Python 3 sudah terpasang.
2. Unduh atau clone repository.
3. Buka terminal pada folder proyek.
4. Jalankan perintah:

```bash
python main.py
```

## Alur kolaborasi GitHub
1. Project Maintainer membuat repository public dan mengunggah kerangka awal.
2. Anggota lain melakukan fork atau diundang sebagai collaborator.
3. Setiap anggota membuat branch sendiri, misalnya `fitur-operasi`, `fitur-riwayat`, dan `fitur-validasi`.
4. Anggota mengerjakan file sesuai pembagian tugas, lalu melakukan commit dan push.
5. Anggota mengajukan Pull Request ke branch `main`.
6. Project Maintainer memeriksa dan melakukan merge setelah kode diuji.

## 6. Dokumentasi Teknis

Program Kalkulator Sederhana Python dibuat menggunakan bahasa pemrograman Python. Program ini terdiri dari beberapa file yang saling terhubung.

### A. Struktur dan Fungsi Program

| Nama File | Fungsi |
|---|---|
| main.py | Menjalankan kalkulator melalui Terminal. |
| operations.py | Mengatur operasi matematika. |
| validation.py | Memvalidasi input pengguna. |
| history.py | Menyimpan dan menampilkan riwayat perhitungan. |
| README.md | Berisi dokumentasi program. |

### B. Alur Kerja Program

1. Pengguna membuka aplikasi kalkulator.
2. Pengguna memasukkan angka pertama.
3. Pengguna memilih operasi matematika.
4. Pengguna memasukkan angka kedua.
5. Program memvalidasi input.
6. Program melakukan perhitungan.
7. Hasil perhitungan ditampilkan.
8. Riwayat perhitungan disimpan.

### C. Flowchart Program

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


**Bagian 7 – Daftar Kontributor**

```markdownoh
## 7. Daftar Kontributor

Proyek ini dikerjakan oleh empat anggota kelompok:

| No. | Nama Anggota | NIM | Username GitHub |
|---|---|---|---|
| 1 | Clairine Zildjian Rambi | 260211060022 | clairinezildjianrambi-hue |
| 2 | Theophillia Gahetto | 260211060015 | theophilliagah etto026-netizen |
| 3 | Michella Julia Kasih Nona Lumansik | 260211060126 | michellalumansik026-sudo |
| 4 | Dea Yemima Tombuku | 260211060072 | yemimatombuku-cloud |

Setiap anggota kelompok berkontribusi dalam pengembangan program dan dokumentasi melalui GitHub.

Project Maintainer bertanggung jawab mengelola repository utama, memeriksa Pull Request, dan melakukan merge perubahan anggota kelompok.

## 8. Penutup

Melalui proyek Kalkulator Sederhana Python ini, kami telah mempelajari penerapan bahasa pemrograman Python dalam membuat aplikasi perhitungan matematika dasar.

Dalam pengerjaan proyek ini, kami memperoleh pemahaman mengenai penggunaan fungsi, pembagian modul program, validasi input, serta pengelolaan riwayat perhitungan.

Selain itu, kami juga mendapatkan pengalaman bekerja sama menggunakan Git dan GitHub, mulai dari membuat repository, mengelola branch, melakukan commit, pull request, merge, hingga menyelesaikan konflik.

Dengan adanya proyek ini, kami berharap dapat meningkatkan kemampuan pemrograman Python dan kemampuan bekerja sama dalam sebuah tim.

## Catatan
Riwayat perhitungan disimpan sementara selama program berjalan dan akan kosong kembali ketika program ditutup.
