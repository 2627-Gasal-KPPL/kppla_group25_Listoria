# Testing: Listoria

## Test Cases (Run 1)
| ID | Req | Input | Expected | Actual | Result |
|----|-----|-------|----------|--------|--------|
| T1 | R1, R9 | Jalankan `python Listoria.py` saat `listoria.json` belum ada | Mulai dengan daftar kosong, tampilkan daftar perintah (`add`, `list`, `update`, `delete`, `quit`) dan prompt `>` | Mulai dengan daftar kosong, daftar perintah dan prompt `>` tampil | Pass |
| T2 | R3, R11 | `list` (saat belum ada item) | `"Belum ada data"` | `"Belum ada data"` | Pass |
| T3 | R2, R7, R8, R10 | `add` -> judul: `Frieren`, jenis: `Anime`, progress: `Episode 18` | Item tersimpan ke `listoria.json` dan tampil `"Data berhasil disimpan"` | Item tersimpan ke `listoria.json` dan tampil `"Data berhasil disimpan"` | Pass |
| T4 | R10, R11 | `add` -> judul: `""` (kosong) | `"Judul tidak boleh kosong"` | `"Judul tidak boleh kosong"` | Pass |
| T5 | R10, R11 | `add` -> judul: `Blasphemous`, jenis: `""` (kosong) | `"Jenis tidak boleh kosong"` | `"Jenis tidak boleh kosong"` | Pass |
| T6 | R10, R11 | `add` -> judul: `Blasphemous`, jenis: `Game`, progress: `""` (kosong) | `"Progress tidak boleh kosong"` | `"Progress tidak boleh kosong"` | Pass |
| T7 | R11 | `add Frieren` | `"Format: add"` | `"Format: add"` | Pass |
| T8 | R3 | `list` (setelah `Frieren` tersimpan) | `1. [Anime] Frieren - Progress: Episode 18` | `1. [Anime] Frieren - Progress: Episode 18` | Pass |
| T9 | R11 | `list semua` | `"Format: list"` | `"Format: list"` | Pass |
| T10 | R4, R7, R8, R10 | `update progress 1` -> progress baru: `Episode 20` | Progress item 1 berubah menjadi `Episode 20`, tersimpan ke `listoria.json`, tampil `"Data berhasil disimpan"` | Progress item 1 berubah menjadi `Episode 20`, tersimpan ke `listoria.json`, tampil `"Data berhasil disimpan"` | Pass |
| T11 | R11 | `update` | `"Format: update <title\|type\|progress> <nomor>"` | `"Format: update <title\|type\|progress> <nomor>"` | Pass |
| T12 | R11 | `update nama 1` | `"Bagian tidak valid, gunakan title, type, atau progress"` | `"Bagian tidak valid, gunakan title, type, atau progress"` | Pass |
| T13 | R11 | `update progress abc` | `"Nomor harus berupa angka"` | `"Nomor harus berupa angka"` | Pass |
| T14 | R11 | `update progress -1` | `"Nomor harus berupa angka"` | `"Nomor harus berupa angka"` | Pass |
| T15 | R11 | `update progress 99` | `"Nomor tidak ditemukan"` | `"Nomor tidak ditemukan"` | Pass |
| T16 | R10, R11 | `update title 1` -> judul baru: `""` (kosong) | `"Judul tidak boleh kosong"` dan data lama tidak berubah | `"Judul tidak boleh kosong"` dan data lama tidak berubah | Pass |
| T17 | R5, R7, R8 | `delete 1` | Item 1 dihapus, `listoria.json` diperbarui, tampil `"Data berhasil disimpan"` | Item 1 dihapus, `listoria.json` diperbarui, tampil `"Data berhasil disimpan"` | Pass |
| T18 | R11 | `delete` | `"Format: delete <nomor>"` | `"Format: delete <nomor>"` | Pass |
| T19 | R11 | `delete abc` | `"Nomor harus berupa angka"` | `"Nomor harus berupa angka"` | Pass |
| T20 | R11 | `delete 0` | `"Nomor tidak ditemukan"` | `"Nomor tidak ditemukan"` | Pass |
| T21 | R11 | `""` (hanya menekan Enter pada prompt `>`) | `"Perintah tidak boleh kosong"` lalu kembali ke prompt `>` | `"Perintah tidak boleh kosong"` lalu kembali ke prompt `>` | Pass |
| T22 | R11 | `hapus` | `"Perintah tidak dikenal"` lalu kembali ke prompt `>` | `"Perintah tidak dikenal"` lalu kembali ke prompt `>` | Pass |
| T23 | R11 | `quit sekarang` | `"Format: quit"` | `"Format: quit"` | Pass |
| T24 | R6 | `quit` | `"Terima kasih, sampai jumpa!"` dan aplikasi berhenti | `"Terima kasih, sampai jumpa!"` dan aplikasi berhenti | Pass |
| T25 | R9 | Jalankan ulang `python Listoria.py` setelah menambah data lalu `quit` | Data sebelumnya otomatis dimuat kembali dari `listoria.json` saat `list` dijalankan | Data sebelumnya otomatis dimuat kembali dari `listoria.json` | Pass |

## Summary
25 test cases. Run 1: 25 pass, 0 fail.