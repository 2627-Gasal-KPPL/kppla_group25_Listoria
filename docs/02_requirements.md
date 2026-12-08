# Requirements: TodoCLI
## What the App Must Do
| ID | Requirement |
|----|---------------------------------------------------|
| R1 | 	Saat dibuka, aplikasi menampilkan daftar perintah, lalu pengguna mengetik perintah di prompt > |
| R2 | Pengguna bisa menambah item baru dengan perintah add, lalu mengisi judul, jenis, dan progress |
| R3 | Pengguna bisa melihat semua item dengan perintah list, tampil bernomor dengan format [jenis] judul - Progress: progress |
| R4 | 	Pengguna bisa mengubah satu bagian item (title, type, atau progress) dengan perintah update <title|type|progress> <nomor> |
| R5 | 	Pengguna bisa menghapus item dengan perintah delete <nomor> |
| R6 | 	Pengguna bisa keluar dari aplikasi dengan perintah quit |
| R7 | Data disimpan ke file listoria.json setiap kali item ditambah, diubah, atau dihapus |
| R8 | 	Setelah data tersimpan, aplikasi menampilkan pesan "Data berhasil disimpan" |
| R9 | Data dibaca dari listoria.json saat aplikasi dibuka; kalau file belum ada, aplikasi mulai dari daftar kosong |
| R10 | Judul, jenis, dan progress bebas diisi teks apa saja, tetapi tidak boleh kosong |
| R11 | 	Kalau pengguna salah input, aplikasi menampilkan pesan kesalahan, tidak berhenti mendadak, dan kembali ke prompt > |
