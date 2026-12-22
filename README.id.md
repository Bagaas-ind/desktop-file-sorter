<div align="center">

# 🗂️ Desktop File Sorter

### Lebih rapi. Lebih mudah.

Aplikasi desktop Windows ringan untuk membantu merapikan file ke dalam folder berdasarkan ekstensi — dengan preview sebelum file dipindahkan.

[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Windows](https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-0078D4?style=for-the-badge&logo=windows)](https://www.microsoft.com/windows)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter-444444?style=for-the-badge)](https://docs.python.org/3/library/tkinter.html)
[![MIT License](https://img.shields.io/badge/License-MIT-2ea44f?style=for-the-badge)](LICENSE)

[English](README.md) | **Bahasa Indonesia**

[▶ Tonton Demo](https://github.com/Bagaas-ind/desktop-file-sorter/issues/1) · [Laporkan Bug](https://github.com/Bagaas-ind/desktop-file-sorter/issues) · [Lihat Releases](https://github.com/Bagaas-ind/desktop-file-sorter/releases)

</div>

---

## Gambaran umum

Folder Downloads yang penuh file sering membuat dokumen penting sulit ditemukan. Desktop File Sorter membantu merapikannya dengan alur sederhana:

**Pilih folder → Pindai file → Periksa preview → Rapikan.**

Aplikasi mengelompokkan file ke dalam folder berdasarkan ekstensi. Contohnya, PDF masuk ke folder `PDF/`, gambar ke folder sesuai ekstensinya, dan paket installer yang didukung ke folder `INSTALLER/`.

### Sebelum dan sesudah

```text
SEBELUM                                 SESUDAH
Downloads/                              Downloads/
├── tugas.pdf                           ├── PDF/
├── foto-liburan.jpg        ─────────▶  │   └── tugas.pdf
├── arsip.zip                           ├── JPG/
└── setup.exe                           │   └── foto-liburan.jpg
                                        ├── ZIP/
                                        │   └── arsip.zip
                                        └── INSTALLER/
                                            └── setup.exe
```

## Fitur utama

| Fitur | Penjelasan |
| --- | --- |
| Pilih folder | Gunakan folder Downloads Windows atau pilih folder lain. |
| Scan dan preview | Periksa file yang ditemukan beserta folder tujuan sebelum proses dimulai. |
| Pengelompokan otomatis | Kelompokkan dokumen, gambar, audio, video, arsip, dan file kode berdasarkan ekstensi. |
| Pengelompokan installer | Masukkan paket installer yang didukung ke folder `INSTALLER`. |
| Perlindungan nama duplikat | Tambahkan nomor pada nama file jika nama tujuan sudah digunakan, bukan sengaja menimpa file yang ada. |
| Riwayat operasi | Lihat kembali batch perapian sebelumnya. |
| Undo | Kembalikan file ke lokasi awal selama lokasi tersebut masih tersedia. |
| Proses lokal | Pengelolaan file dan pengaturan aplikasi dilakukan secara lokal, tanpa akun atau layanan online. |

## Cara menggunakan aplikasi

1. Jalankan aplikasi.
2. Buka **Settings** dan periksa folder tujuan. Secara default, aplikasi menggunakan folder **Downloads** Windows.
3. Pilih **Browse** jika ingin menggunakan folder lain, lalu simpan pengaturan.
4. Buka **Organize Files**, kemudian pilih **Scan Ulang**.
5. Periksa daftar file dan folder tujuan yang ditampilkan.
6. Pilih **RAPIKAN DOWNLOADS SEKARANG**, lalu konfirmasi prosesnya.
7. Buka **History** untuk melihat batch sebelumnya atau gunakan **Undo** jika ingin mengembalikan file.

> **Cakupan pemindaian:** Aplikasi hanya memindai file yang berada langsung di dalam folder pilihan. Isi subfolder tidak dipindai secara rekursif.

## Bagian-bagian aplikasi

| Bagian | Fungsi |
| --- | --- |
| Dashboard | Menampilkan folder pilihan dan ringkasan jumlah file serta kategori. |
| Organize Files | Memindai file, menampilkan preview, dan menjalankan proses perapian. |
| History | Menampilkan batch sebelumnya dan menyediakan fitur Undo. |
| Settings | Mengubah folder tujuan dan pengaturan konfirmasi. |
| About | Menampilkan informasi aplikasi. |

## Instalasi

### Persyaratan

- Windows 10 atau Windows 11.
- Python 3.12 atau lebih baru (versi yang digunakan pada workflow CI).
- Tkinter, biasanya sudah termasuk dalam installer Python standar untuk Windows.
- Git bersifat opsional dan hanya diperlukan jika memilih metode clone.

### Pilihan 1 — Download ZIP

1. Buka halaman [repository](https://github.com/Bagaas-ind/desktop-file-sorter).
2. Pilih **Code → Download ZIP**.
3. Ekstrak file ZIP.
4. Buka folder hasil ekstrak yang berisi `main.py`.
5. Buka PowerShell atau Command Prompt di folder tersebut.
6. Jalankan:

```powershell
python main.py
```

### Pilihan 2 — Clone dengan Git

Pasang [Python](https://www.python.org/downloads/windows/) dan [Git](https://git-scm.com/download/win) terlebih dahulu. Saat memasang Python, aktifkan opsi **Add Python to PATH**.

```powershell
git clone https://github.com/Bagaas-ind/desktop-file-sorter.git
cd desktop-file-sorter
python main.py
```

### Dependency

Aplikasi menggunakan standard library Python, termasuk Tkinter. Jadi, tidak diperlukan package pihak ketiga hanya untuk menjalankan aplikasi.

Tools opsional di dalam `requirements.txt` digunakan untuk pengembangan dan packaging:

```powershell
python -m pip install -r requirements.txt
```

## Keamanan dan batasan

Aplikasi memindahkan file antarfolder. Sebelum menggunakannya pada data penting, perhatikan hal berikut:

- **Periksa sebelum konfirmasi.** Pastikan preview dan folder tujuan sudah benar.
- **Coba folder uji terlebih dahulu.** Gunakan salinan beberapa file untuk memahami hasilnya.
- **Simpan backup terpisah.** Fitur Undo bukan pengganti sistem backup.
- **Jangan hentikan proses secara paksa.** Hindari menutup aplikasi atau mematikan Windows saat file sedang dipindahkan.
- **Nama file duplikat ditangani.** Organizer menggunakan nama bernomor jika nama tujuan sudah digunakan.
- **Undo dapat berjalan sebagian.** File tidak dapat dikembalikan jika lokasi asalnya sudah ditempati file lain.

### File yang dilewati scanner

Scanner melewati direktori, symbolic link, hidden dotfiles, dan beberapa file metadata aplikasi. Isi subfolder tidak diperiksa secara rekursif.

### Lokasi penyimpanan data lokal

Pengaturan dan riwayat operasi disimpan secara lokal untuk akun Windows yang sedang digunakan:

```text
%APPDATA%\DesktopFileSorter\
```

Pada sistem yang tidak memiliki environment variable Windows `APPDATA`, aplikasi menggunakan lokasi `~/.desktopfilesorter/`.

## Menjalankan pengujian

Jalankan perintah berikut dari root proyek:

```powershell
python -m unittest discover -s tests -v
```

Perintah pengujian yang sama digunakan oleh workflow GitHub Actions pada repository ini.

## Membuat executable Windows (opsional)

Kamu bisa mengemas aplikasi sendiri menggunakan [PyInstaller](https://pyinstaller.org/):

```powershell
python -m pip install pyinstaller
pyinstaller --noconfirm --clean --onefile --windowed --name DesktopFileSorter main.py
```

File executable akan dibuat di:

```text
dist/DesktopFileSorter.exe
```

File installer atau executable siap unduh **belum disediakan secara default**. Periksa bagian [Releases](https://github.com/Bagaas-ind/desktop-file-sorter/releases) jika sudah ada build yang dipublikasikan.

## Teknologi yang digunakan

| Teknologi | Peran |
| --- | --- |
| **Python** | Logika utama aplikasi. |
| **Tkinter / ttk** | Komponen antarmuka desktop. |
| **pathlib** | Pengelolaan path file dan direktori. |
| **shutil** | Operasi pemindahan file. |
| **JSON** | Penyimpanan pengaturan dan riwayat secara lokal. |
| **unittest** | Pengujian otomatis. |
| **PyInstaller** | Packaging opsional menjadi executable Windows. |

## Kontribusi

Laporan bug, saran, dan Pull Request sangat terbuka.

1. Fork repository ini.
2. Buat branch khusus untuk perubahan.
3. Tambahkan atau perbarui test jika ada perubahan perilaku.
4. Jalankan seluruh test.
5. Buat Pull Request dengan penjelasan masalah dan solusi yang diusulkan.

Baca [CONTRIBUTING.md](CONTRIBUTING.md) untuk panduan kontribusi. Untuk bug dan usulan fitur, gunakan [GitHub Issues](https://github.com/Bagaas-ind/desktop-file-sorter/issues).

## Lisensi

Proyek ini menggunakan [MIT License](LICENSE).

---

<div align="center">

**Desktop File Sorter**  
*Less clutter. More clarity.*

Dibuat oleh [Bagaas-ind](https://github.com/Bagaas-ind)

Jika proyek ini bermanfaat, pertimbangkan untuk memberikan ⭐.

</div>
