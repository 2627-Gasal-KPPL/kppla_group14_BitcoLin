_**kppla_group14_BitcoLin**_

# **Habitly**

Aplikasi CLI sederhana untuk mencatat dan mengelola kebiasaan harian (_habit_), juga memantau progres penyelesaiannya setiap hari.

## Member (anggota)

- Chairunnisa Tsabitah (NRP: 5025251023)
- Lina Mushlihah (NRP: 5025251063)


## How to Run (Cara menjalankan)

Dengan Python 3.8 atau versi terbaru
(Tidak perlu library tambahan)

```
python src/habitly.py
```

Data disimpan otomatis di `habits.json` pada folder tempat perintah dijalankan.

## Command Features

| Perintah | Fungsi |
| -------- | ------ |
| `add <nama>` | Tambah habit baru |
| `list` | Lihat semua habit dan statusnya hari ini |
| `done <nomor>` | Tandai habit selesai untuk hari ini |
| `progress` | Lihat progres penyelesaian hari ini |
| `delete <nomor>` | Hapus habit |
| `help` | Tampilkan bantuan |
| `exit` | Keluar |

## User Flow (Example) 

```
> add Baca buku
Habit 1 ditambahkan: Baca buku
> add Olahraga
Habit 2 ditambahkan: Olahraga
> done 1
Habit 1 ditandai selesai: Baca buku
> list
1. [x] Baca buku
2. [ ] Olahraga
> progress
Progres hari ini (2026-12-12): 1/2 habit selesai (50%)
> done abc
Silakan masukkan nomor yang valid
> exit
Sampai jumpa!
```


## Dokumen

| Tahap | File |
| ----- | ---- |
| Plan | `docs/01_plan.md` |
| Requirements | `docs/02_requirements.md` |
| Use Case | `docs/03_use_case/use_cases.md` |
| Design | `docs/04_design.md` |
| Testing | `docs/05_testing.md` |
| Slides | `docs/slides.pdf` |
