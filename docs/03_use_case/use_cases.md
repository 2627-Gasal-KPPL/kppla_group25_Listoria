# Use Cases: Listoria

![Use case diagram](use_case_diagram.png)

## UC1: Tambah Item
- **Actor:** Pengguna
- **Requirement:** R2, R7, R8, R10
- **Main steps:**
  1. Pengguna mengetik `add`
  2. Aplikasi meminta judul, jenis, dan progress satu per satu
  3. Pengguna mengisi ketiganya
  4. Aplikasi menyimpan item baru ke `listoria.json`
  5. Aplikasi menampilkan "Data berhasil disimpan"
- **Wrong input:**
  - Judul kosong: aplikasi menampilkan "Judul tidak boleh kosong"
  - Jenis kosong: aplikasi menampilkan "Jenis tidak boleh kosong"
  - Progress kosong: aplikasi menampilkan "Progress tidak boleh kosong"
  - Ada teks setelah `add` (misalnya `add Buy milk`): aplikasi menampilkan "Format: add"

## UC2: Lihat Daftar
- **Actor:** Pengguna
- **Requirement:** R3
- **Main steps:**
  1. Pengguna mengetik `list`
  2. Aplikasi mengambil semua item yang tersimpan
  3. Aplikasi menampilkan daftar bernomor dengan format `[jenis] judul - Progress: progress`
- **Wrong input:**
  - Belum ada item: aplikasi menampilkan "Belum ada data"
  - Ada teks setelah `list`: aplikasi menampilkan "Format: list"

## UC3: Ubah Item
- **Actor:** Pengguna
- **Requirement:** R4, R7, R8, R10
- **Main steps:**
  1. Pengguna mengetik `update <title|type|progress> <nomor>`, misalnya `update progress 1`
  2. Aplikasi memeriksa format perintah, bagian yang dipilih, dan nomor item
  3. Aplikasi meminta nilai baru: "Masukkan judul baru:", "Masukkan jenis baru:", atau "Masukkan progress baru:" sesuai bagian yang dipilih
  4. Pengguna mengetik nilai baru
  5. Aplikasi hanya mengubah bagian itu dan menyimpannya ke `listoria.json`
  6. Aplikasi menampilkan "Data berhasil disimpan"
- **Wrong input:**
  - Format perintah salah (misalnya `update` atau `update progress`): aplikasi menampilkan "Format: update <title|type|progress> <nomor>"
  - Bagian bukan title, type, atau progress (misalnya `update nama 1`): aplikasi menampilkan "Bagian tidak valid, gunakan title, type, atau progress"
  - Nomor bukan angka bulat (misalnya `abc`, `1.5`, atau `-1`): aplikasi menampilkan "Nomor harus berupa angka"
  - Nomor tidak ada di daftar (misalnya `0` atau `99`, atau daftar masih kosong): aplikasi menampilkan "Nomor tidak ditemukan"
  - Nilai baru kosong: aplikasi menampilkan "Judul tidak boleh kosong", "Jenis tidak boleh kosong", atau "Progress tidak boleh kosong" sesuai bagian yang diubah, dan data lama tidak berubah

## UC4: Hapus Item
- **Actor:** Pengguna
- **Requirement:** R5, R7, R8
- **Main steps:**
  1. Pengguna mengetik `delete <nomor>`, misalnya `delete 1`
  2. Aplikasi memeriksa format perintah dan nomor item
  3. Aplikasi menghapus item tersebut
  4. Aplikasi menyimpan perubahan ke `listoria.json`
  5. Aplikasi menampilkan "Data berhasil disimpan"
- **Wrong input:**
  - Format perintah salah (misalnya `delete` atau `delete 1 2`): aplikasi menampilkan "Format: delete <nomor>"
  - Nomor bukan angka bulat (misalnya `abc`, `1.5`, atau `-1`): aplikasi menampilkan "Nomor harus berupa angka"
  - Nomor tidak ada di daftar (misalnya `0` atau `99`, atau daftar masih kosong): aplikasi menampilkan "Nomor tidak ditemukan"

## UC5: Keluar
- **Actor:** Pengguna
- **Requirement:** R6
- **Main steps:**
  1. Pengguna mengetik `quit`
  2. Aplikasi menampilkan "Terima kasih, sampai jumpa!"
  3. Aplikasi berhenti
- **Wrong input:**
  - Ada teks setelah `quit`: aplikasi menampilkan "Format: quit"