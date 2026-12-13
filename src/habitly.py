import json
import os
from datetime import date

DATA_FILE = os.environ.get("HABITLY_DATA", "habits.json")

MSG_EMPTY_NAME = "Nama habit tidak boleh kosong"
MSG_NO_HABITS = "Tidak ada habit yang ditemukan"
MSG_NOT_FOUND = "Habit tidak ditemukan"
MSG_INVALID_NUMBER = "Silakan masukkan nomor yang valid"
MSG_ALREADY_DONE = "Habit ini sudah diselesaikan hari ini"
MSG_NOTHING_TO_DELETE = "Tidak ada habit yang bisa dihapus"
MSG_UNKNOWN = "Perintah tidak dikenal. Ketik 'help' untuk melihat daftar perintah"

HELP_TEXT = """Perintah:
  add <nama>       Tambah habit baru
  list             Lihat semua habit
  done <nomor>     Tandai habit selesai hari ini
  progress         Lihat progres hari ini
  delete <nomor>   Hapus habit
  help             Tampilkan bantuan
  exit             Keluar"""


def _is_valid_data(data):
    if not isinstance(data, list):
        return False
    for item in data:
        if not isinstance(item, dict):
            return False
        if not isinstance(item.get("name"), str) or not item["name"].strip():
            return False
        dates = item.get("completed_dates")
        if not isinstance(dates, list) or not all(isinstance(d, str) for d in dates):
            return False
    return True


def load_habits(path=DATA_FILE):
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if _is_valid_data(data):
            return data
    except (json.JSONDecodeError, OSError, UnicodeDecodeError):
        pass
    try:
        os.replace(path, path + ".bak")
        print(f"Peringatan: {path} rusak, disimpan sebagai {path}.bak. Mulai dengan daftar kosong.")
    except OSError:
        print(f"Peringatan: {path} tidak bisa dibaca. Mulai dengan daftar kosong.")
    return []


def save_habits(habits, path=DATA_FILE):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(habits, f, ensure_ascii=False, indent=2)
        return True
    except OSError:
        print("Peringatan: data tidak bisa disimpan ke file")
        return False


def add_habit(habits, name):
    name = name.strip()
    if not name:
        return MSG_EMPTY_NAME
    habits.append({"name": name, "completed_dates": []})
    return f'Habit {len(habits)} ditambahkan: {name}'


def list_habits(habits, today):
    if not habits:
        return MSG_NO_HABITS
    lines = []
    for i, habit in enumerate(habits, start=1):
        mark = "x" if today in habit["completed_dates"] else " "
        lines.append(f"{i}. [{mark}] {habit['name']}")
    return "\n".join(lines)


def mark_done(habits, arg, today):
    index, error = parse_number(arg, habits)
    if error:
        return error
    habit = habits[index]
    if today in habit["completed_dates"]:
        return MSG_ALREADY_DONE
    habit["completed_dates"].append(today)
    return f'Habit {index + 1} ditandai selesai: {habit["name"]}'


def delete_habit(habits, arg):
    if not habits:
        return MSG_NOTHING_TO_DELETE
    index, error = parse_number(arg, habits)
    if error:
        return error
    removed = habits.pop(index)
    return f'Habit dihapus: {removed["name"]}'


def handle_command(line, habits, today):
    parts = line.strip().split(None, 1)
    if not parts:
        return "", False
    command = parts[0].lower()
    arg = parts[1] if len(parts) > 1 else ""
    before = json.dumps(habits)

    if command == "add":
        message = add_habit(habits, arg)
    elif command == "list":
        message = list_habits(habits, today)
    elif command == "done":
        message = mark_done(habits, arg, today)
    elif command == "progress":
        message = daily_progress(habits, today)
    elif command == "delete":
        message = delete_habit(habits, arg)
    elif command == "help":
        message = HELP_TEXT
    else:
        message = MSG_UNKNOWN
    return message, json.dumps(habits) != before


def main():
    habits = load_habits()
    print("Habitly - ketik 'help' untuk bantuan, 'exit' untuk keluar")
    while True:
        try:
            line = input("> ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if line.strip().lower() == "exit":
            break
        message, changed = handle_command(line, habits, date.today().isoformat())
        if message:
            print(message)
        if changed:
            save_habits(habits)
    print("Sampai jumpa!")


if __name__ == "__main__":
    main()
