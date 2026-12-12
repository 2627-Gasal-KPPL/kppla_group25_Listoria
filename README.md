# Listoria
Aplikasi CLI berbasis Python untuk mencatat, melihat, memperbarui, dan menghapus daftar progres hiburan seperti game, anime, dan buku dengan penyimpanan data otomatis ke file `listoria.json`.

## Members
- Aston Justin Holiwono (NRP: 5025251035)
- Rado Putra Yustisiawan (NRP: 5025251048)

## How to Run
```
python src/Listoria.py
```

## Example
```
=== LISTORIA ===
Perintah tersedia:
1. add
2. list
3. update <title|type|progress> <nomor>
4. delete <nomor>
5. quit
> add
Masukkan judul: Hollow Knight
Masukkan jenis: Game
Masukkan progress: 78%
Data berhasil disimpan
> add
Masukkan judul: One Piece
Masukkan jenis: Anime
Masukkan progress: Episode 789
Data berhasil disimpan
> add
Masukkan judul: Kagurabachi
Masukkan jenis: Manga
Masukkan progress: Chapter 21
Data berhasil disimpan
> list
1. [Game] Hollow Knight - Progress: 78%
2. [Anime] One Piece - Progress: Episode 789
3. [Manga] Kagurabachi - Progress: Chapter 21
> update progress 1
Masukkan progress baru: 80%
Data berhasil disimpan
> delete 3
Data berhasil disimpan
> list
1. [Game] Hollow Knight - Progress: 80%
2. [Anime] One Piece - Progress: Episode 789
> quit
Terima kasih, sampai jumpa!
```