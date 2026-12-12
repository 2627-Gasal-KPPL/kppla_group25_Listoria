import json
import os

FILE_NAME = "listoria.json"

def load_items():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        return json.load(file)

def save_items(items):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(items, file, indent=2, ensure_ascii=False)
    print("Data berhasil disimpan")

def show_commands():
    print("=== LISTORIA ===")
    print("Perintah tersedia:")
    print("1. add")
    print("2. list")
    print("3. update <title|type|progress> <nomor>")
    print("4. delete <nomor>")
    print("5. quit")

def add_item(items):
    title = input("Masukkan judul: ").strip()
    if title == "":
        print("Judul tidak boleh kosong")
        return

    item_type = input("Masukkan jenis: ").strip()
    if item_type == "":
        print("Jenis tidak boleh kosong")
        return

    progress = input("Masukkan progress: ").strip()
    if progress == "":
        print("Progress tidak boleh kosong")
        return

    items.append({
        "title": title,
        "type": item_type,
        "progress": progress
    })
    save_items(items)

def list_items(items):
    if len(items) == 0:
        print("Belum ada data")
        return

    for i in range(len(items)):
        item = items[i]
        print(f"{i + 1}. [{item['type']}] {item['title']} - Progress: {item['progress']}")