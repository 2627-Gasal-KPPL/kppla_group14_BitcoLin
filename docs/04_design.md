# Design: Habitly

## Perintah (Commands)

| Perintah | Fungsi | Contoh | Req |
| -------- | ------ | ------ | --- |
| `add <nama>` | Menambah habit baru | `add Baca buku` | R1 |
| `list` | Menampilkan semua habit beserta status hari ini | `list` | R2 |
| `done <nomor>` | Menandai habit selesai untuk hari ini | `done 2` | R3 |
| `progress` | Menampilkan progres penyelesaian hari ini | `progress` | R4 |
| `delete <nomor>` | Menghapus habit | `delete 1` | R5 |
| `help` | Menampilkan daftar perintah (pendukung) | `help` | - |
| `exit` | Menutup aplikasi (pendukung) | `exit` | - |

Aturan umum:
- Nama perintah tidak membedakan huruf besar/kecil (`ADD` sama dengan `add`).
- `<nomor>` adalah nomor urut dari `list` (dimulai dari 1).
- Perintah yang tidak dikenal menampilkan pesan error (error massage), aplikasi tidak berhenti.

## Penyimpanan Data (Data Storage)

Data disimpan dalam berkas JSON `habits.json` di folder tempat aplikasi dijalankan. Berkas dibaca saat aplikasi mulai dan ditulis ulang setiap ada perubahan (`add`, `done`, `delete`).

contoh data habit:

```json
[
  {"name": "Baca buku", "completed_dates": ["2026-12-11", "2026-12-12"]},
  {"name": "Olahraga", "completed_dates": []}
]
```

## Struktur Kode (Code Structure)

| Fungsi | Tugas | Req |
| ------ | ----- | --- |
| `add_habit(habits, name)` | Validasi nama, menambah habit baru | R1 |
| `list_habits(habits, today)` | Membuat teks daftar habit beserta status | R2 |
| `mark_done(habits, arg, today)` | Validasi nomor, menandai selesai hari ini | R3 |
| `daily_progress(habits, today)` | Menghitung jumlah selesai dan persentase | R4 |
| `delete_habit(habits, arg)` | Validasi nomor, menghapus habit | R5 |
| `parse_number(arg, habits)` | Memeriksa input nomor (angka, dalam rentang) | R3, R5 |
| `load_habits(path)` | Membaca `habits.json` | R1-R5 |
| `save_habits(habits, path)` | Menulis `habits.json` | R1, R3, R5 |
| `handle_command(line, habits, today)` | Membaca perintah dan memanggil fungsi yang sesuai | R1-R5 |
| `main()` | Perulangan input pengguna sampai `exit` | - |


## Format Tampilan

```
> list
1. [x] Baca buku
2. [ ] Olahraga
> progress
Progres hari ini (2026-12-12): 1/2 habit selesai (50%)
```

`[x]` berarti sudah selesai hari ini, `[ ]` berarti belum.


## Traceability (Keterkaitan Use Case)

| Req | Use Case | Perintah | Fungsi |
| --- | -------- | -------- | ------ |
| R1 | UC1 | `add` | `add_habit()` |
| R2 | UC2 | `list` | `list_habits()` |
| R3 | UC3 | `done` | `mark_done()` |
| R4 | UC4 | `progress` | `daily_progress()` |
| R5 | UC5 | `delete` | `delete_habit()` |
