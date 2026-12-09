# Design: Listoria

## Commands
| Command | What it does | Example |
|---------|--------------|---------|
| `add` | Add a new item after prompting for title, type, and progress | `add` |
| `list` | Show all saved items numbered as `[jenis] judul - Progress: progress` | `list` |
| `update <title\|type\|progress> <number>` | Update a specific field (`title`, `type`, or `progress`) of an item by its number | `update progress 1` |
| `delete <number>` | Delete an item by its number | `delete 1` |
| `quit` | Print exit greeting and close the application | `quit` |

## Data Storage
Items are saved in `listoria.json` as a JSON list of objects:
```json
[
  {
    "title": "Frieren: Beyond Journey's End",
    "type": "Anime",
    "progress": "Episode 18"
  },
  {
    "title": "Blasphemous",
    "type": "Game",
    "progress": "65%"
  }
]
```

## Code Structure
| Function | Job | Req |
|----------------|----------------------|--------|
| `load_items()` | Memuat data item dari `listoria.json` saat aplikasi dibuka atau mengembalikan daftar kosong jika file belum ada | R1, R9, R11 |
| `save_items()` | Menyimpan daftar item ke `listoria.json` dan menampilkan `"Data berhasil disimpan"` | R7, R8, R11 |
| `show_commands()` | Menampilkan daftar perintah yang tersedia (`add`, `list`, `update`, `delete`, `quit`) | R1 |
| `add_item()` | Meminta input judul, jenis, dan progress, memvalidasi agar tidak kosong, lalu menyimpan data | R2, R7, R8, R10, R11 |
| `list_items()` | Menampilkan daftar item bernomor atau `"Belum ada data"` jika daftar kosong | R3, R11 |
| `update_item(args)` | Memvalidasi format perintah, nama bagian (`title`, `type`, `progress`), nomor item, dan nilai baru tidak kosong, lalu memperbarui dan menyimpan data | R4, R7, R8, R10, R11 |
| `delete_item(args)` | Memvalidasi format perintah dan nomor item, menghapus item, lalu menyimpan perubahan | R5, R7, R8, R11 |
| `quit_app()` | Menampilkan `"Terima kasih, sampai jumpa!"` dan menghentikan perulangan aplikasi | R6, R11 |
| `handle_command(line)` | Memproses input dari prompt `>`, mengarahkan ke perintah yang sesuai, atau menampilkan pesan kesalahan | R1, R11 |
