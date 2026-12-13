import json
import os
from datetime import date

# Lokasi file bisa diganti lewat environment variable supaya test memakai file
# sementara dan tidak menimpa data pengguna yang sebenarnya.
DATA_FILE = os.environ.get("HABITLY_DATA", "habits.json")

# Semua Pesan yang ditampilkan untuk Error Prevention 
MSG_EMPTY_NAME = "Nama habit tidak boleh kosong"
MSG_NO_HABITS = "Tidak ada habit yang ditemukan"
MSG_NOT_FOUND = "Habit tidak ditemukan"
MSG_INVALID_NUMBER = "Silakan masukkan nomor yang valid"
MSG_ALREADY_DONE = "Habit ini sudah diselesaikan hari ini"
MSG_NO_PROGRESS = "Tidak ada habit untuk dipantau hari ini"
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


# ---------- Penyimpanan data ----------

def _is_valid_data(data):
    """Memeriksa apakah isi JSON sesuai format di design."""
    # File bisa diubah manual atau rusak. Isinya divalidasi dulu supaya fungsi lain
    # tidak crash (KeyError/TypeError) saat mengakses "name" atau "completed_dates".
    if not isinstance(data, list):
        return False
    for item in data:
        if not isinstance(item, dict):
            return False
        # Nama kosong dianggap tidak valid supaya tidak ada habit yang tidak terlihat di daftar.
        if not isinstance(item.get("name"), str) or not item["name"].strip():
            return False
        dates = item.get("completed_dates")
        if not isinstance(dates, list) or not all(isinstance(d, str) for d in dates):
            return False
    return True


def load_habits(path=DATA_FILE):
    """Membaca habits.json. File rusak dipindah ke .bak, lalu mulai kosong."""
    # File belum ada dianggap normal, bukan error. Aplikasi tetap bisa berjalan dengan daftar kosong.
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if _is_valid_data(data):
            return data
    # Apa pun penyebab gagal baca (JSON rusak, izin akses, encoding), jalurnya sama:
    # aplikasi tetap harus bisa berjalan dan tidak boleh crash.
    except (json.JSONDecodeError, OSError, UnicodeDecodeError):
        pass
    try:
        # File rusak dipindah (bukan dihapus atau dibiarkan) supaya data lama masih bisa
        # diselamatkan. Kalau dibiarkan, penyimpanan berikutnya akan menimpanya.
        os.replace(path, path + ".bak")
        print(f"Peringatan: {path} rusak, disimpan sebagai {path}.bak. Mulai dengan daftar kosong.")
    except OSError:
        print(f"Peringatan: {path} tidak bisa dibaca. Mulai dengan daftar kosong.")
    return []


def save_habits(habits, path=DATA_FILE):
    """Menulis habits.json. Mengembalikan True jika berhasil."""
    try:
        with open(path, "w", encoding="utf-8") as f:
            # ensure_ascii=False agar karakter non-ASCII tetap terbaca di file,
            # indent=2 agar file mudah dibaca dan dicek manusia saat debugging.
            json.dump(habits, f, ensure_ascii=False, indent=2)
        return True
    except OSError:
        # Gagal menulis (misalnya folder read-only) hanya diberi peringatan
        # Aplikasi tdk dihentikan karena data di memori masih bisa dipakai pengguna.
        print("Peringatan: data tidak bisa disimpan ke file")
        return False


# ---------- Logika perintah ----------

def parse_number(arg, habits):
    """Mengubah teks menjadi indeks (0-based). Mengembalikan (indeks, pesan_error)."""
    arg = arg.strip()
    # isascii() mencegah isdigit() menerima karakter seperti (^2) yang membuat int() error
    # Cara ini juga menolak "-1" dan "1.5" tanpa try/except.
    if not (arg.isascii() and arg.isdigit()):
        return None, MSG_INVALID_NUMBER
    number = int(arg)
    # Nomor yang tampil di "list" dimulai dari 1, jadi 0 dan nomor di atas jumlah
    # habit dianggap tidak ditemukan.
    if not 1 <= number <= len(habits):
        return None, MSG_NOT_FOUND
    # Dikonversi ke indeks 0-based agar bisa langsung dipakai pada list.
    return number - 1, None


def add_habit(habits, name):
    """R1: menambah habit baru dengan nama yang tidak kosong."""
    # Spasi saja dianggap kosong supaya tidak ada habit dengan nama yang tak terlihat.
    name = name.strip()
    if not name:
        return MSG_EMPTY_NAME
    habits.append({"name": name, "completed_dates": []})
    # Nomor habit baru sama dengan panjang list, yaitu nomor yang akan tampil di "list".
    return f'Habit {len(habits)} ditambahkan: {name}'


def list_habits(habits, today):
    """R2: daftar semua habit beserta status hari ini."""
    if not habits:
        return MSG_NO_HABITS
    lines = []
    for i, habit in enumerate(habits, start=1):
        # Status dihitung dari tanggal hari ini, bukan disimpan sebagai flag
        # saat hari berganti, semua habit otomatis kembali "belum selesai" tanpa perlu reset manual
        mark = "x" if today in habit["completed_dates"] else " "
        lines.append(f"{i}. [{mark}] {habit['name']}")
    return "\n".join(lines)


def mark_done(habits, arg, today):
    """R3: menandai habit selesai untuk tanggal hari ini."""
    # Validasi nomor dipusatkan di parse_number sehingga aturannya sama untuk done dan delete.
    index, error = parse_number(arg, habits)
    if error:
        return error
    habit = habits[index]
    # Mencegah tanggal yang sama tercatat dua kali supaya data tetap bersih
    # dan jumlah progres tidak menggelembung.
    if today in habit["completed_dates"]:
        return MSG_ALREADY_DONE
    habit["completed_dates"].append(today)
    return f'Habit {index + 1} ditandai selesai: {habit["name"]}'


def daily_progress(habits, today):
    """R4: jumlah dan persentase habit yang selesai hari ini."""
    # Dicek sebelum menghitung persentase agar tidak terjadi pembagian dengan nol
    if not habits:
        return MSG_NO_PROGRESS
    done = sum(1 for h in habits if today in h["completed_dates"])
    total = len(habits)
    percent = done / total * 100
    # Persentase dibulatkan ke bilangan bulat agar tampilan ringkas
    return f"Progres hari ini ({today}): {done}/{total} habit selesai ({percent:.0f}%)"


def delete_habit(habits, arg):
    """R5: menghapus habit berdasarkan nomor."""
    # Dicek lebih dulu supaya pesan yang muncul sesuai UC5 ("tidak ada habit yang bisa
    # dihapus"), bukan "habit tidak ditemukan" yang kurang menjelaskan
    if not habits:
        return MSG_NOTHING_TO_DELETE
    index, error = parse_number(arg, habits)
    if error:
        return error
    removed = habits.pop(index)
    return f'Habit dihapus: {removed["name"]}'


def handle_command(line, habits, today):
    """Menjalankan satu baris perintah.

    Mengembalikan (pesan, berubah). `berubah` True jika data habit berubah
    sehingga perlu disimpan.
    """
    # split(None, 1) hanya memisahkan perintah dari argumennya, sehingga nama habit
    # yang mengandung spasi (misalnya "Baca buku") tetap utuh.
    parts = line.strip().split(None, 1)
    # Baris kosong diabaikan tanpa pesan supaya menekan Enter tidak dianggap perintah salah.
    if not parts:
        return "", False
    # Perintah tidak peka huruf besar/kecil supaya pengguna tidak perlu memikirkannya.
    command = parts[0].lower()
    arg = parts[1] if len(parts) > 1 else ""
    # Snapshot data sebelum perintah dijalankan. Dibandingkan setelahnya untuk tahu apakah
    # perlu menyimpan, tanpa setiap fungsi harus melaporkan perubahannya sendiri.
    before = json.dumps(habits)

    # Deretan fungsi untuk semua command requirement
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
    # Hanya minta simpan jika data benar-benar berubah. Input salah dan perintah baca
    # (list, progress) tidak perlu menulis ulang file.
    return message, json.dumps(habits) != before


def main():
    # Data dimuat sekali di awal, lalu dipakai dari memori selama aplikasi berjalan
    habits = load_habits()
    print("Habitly - ketik 'help' untuk bantuan, 'exit' untuk keluar")
    while True:
        try:
            line = input("> ")
        # Ctrl+D dan Ctrl+C diperlakukan seperti "exit" supaya tidak muncul traceback.
        except (EOFError, KeyboardInterrupt):
            # Pindah baris agar "Sampai jumpa!" tidak menempel di baris prompt.
            print()
            break
        # "exit" ditangani di sini, bukan di handle_command, karena hanya perulangan utama
        # yang bisa menghentikan program.
        if line.strip().lower() == "exit":
            break
        # Tanggal diambil pada setiap perintah, bukan sekali saat mulai, supaya status tetap
        # benar jika aplikasi dibiarkan terbuka sampai melewati tengah malam.
        message, changed = handle_command(line, habits, date.today().isoformat())
        # Pesan kosong (dari baris kosong) tidak perlu dicetak.
        if message:
            print(message)
        # Disimpan langsung setelah tiap perubahan, bukan saat keluar, agar data tidak hilang
        # kalau aplikasi ditutup paksa.
        if changed:
            save_habits(habits)
    print("Sampai jumpa!")


if __name__ == "__main__":
    main()