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

def update_item(items, parts):
    if len(parts) != 3:
        print("Format: update <title|type|progress> <nomor>")
        return

    field = parts[1]
    if field not in ["title", "type", "progress"]:
        print("Bagian tidak valid, gunakan title, type, atau progress")
        return

    if not parts[2].isdigit():
        print("Nomor harus berupa angka")
        return

    number = int(parts[2])
    if number < 1 or number > len(items):
        print("Nomor tidak ditemukan")
        return

    if field == "title":
        new_value = input("Masukkan judul baru: ").strip()
        if new_value == "":
            print("Judul tidak boleh kosong")
            return
    elif field == "type":
        new_value = input("Masukkan jenis baru: ").strip()
        if new_value == "":
            print("Jenis tidak boleh kosong")
            return
    else:
        new_value = input("Masukkan progress baru: ").strip()
        if new_value == "":
            print("Progress tidak boleh kosong")
            return

    items[number - 1][field] = new_value
    save_items(items)

def delete_item(items, parts):
    if len(parts) != 2:
        print("Format: delete <nomor>")
        return

    if not parts[1].isdigit():
        print("Nomor harus berupa angka")
        return

    number = int(parts[1])
    if number < 1 or number > len(items):
        print("Nomor tidak ditemukan")
        return

    items.pop(number - 1)
    save_items(items)

def quit_app():
    print("Terima kasih, sampai jumpa!")

def handle_command(line, items):
    text = line.strip()
    if text == "":
        print("Perintah tidak boleh kosong")
        return True

    parts = text.split()
    command = parts[0]

    if command == "add":
        if len(parts) != 1:
            print("Format: add")
            return True
        add_item(items)
    elif command == "list":
        if len(parts) != 1:
            print("Format: list")
            return True
        list_items(items)
    elif command == "update":
        update_item(items, parts)
    elif command == "delete":
        delete_item(items, parts)
    elif command == "quit":
        if len(parts) != 1:
            print("Format: quit")
            return True
        quit_app()
        return False
    else:
        print("Perintah tidak dikenal")

    return True

def main():
    items = load_items()
    show_commands()

    running = True
    while running:
        line = input("> ")
        running = handle_command(line, items)

if __name__ == "__main__":
    main()