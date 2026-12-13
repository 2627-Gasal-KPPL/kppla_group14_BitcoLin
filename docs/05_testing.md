# Testing: Habitly

## Test Cases (Run 1)

| ID | Req | Input | Expected | Actual | Result |
|---|---|---|---|---|---|
| T1 | R1 | add Baca buku | Habit 1 ditambahkan: Baca buku | Habit 1 ditambahkan: Baca buku | pass |
| T2 | R1 | add | Nama habit tidak boleh kosong | Nama habit tidak boleh kosong | pass |
| T3 | R1 | add Olahraga | Habit 2 ditambahkan: Olahraga | Habit 2 ditambahkan: Olahraga | pass |
| T4 | R1 | add (spasi) | Nama habit tidak boleh kosong | Nama habit tidak boleh kosong | pass |
| T5 | R1 | add   Membaca buku   | Habit 3 ditambahkan: Membaca buku | Habit 3 ditambahkan: Membaca buku | pass |
| T6 | R2 | list | Semua habit ditampilkan dengan nomor dan status | Semua habit ditampilkan dengan nomor dan status | pass |
| T7 | R2 | list (tanpa habit) | Tidak ada habit yang ditemukan | Tidak ada habit yang ditemukan | pass |
| T8 | R2 | list (habit selesai) | Habit ditampilkan dengan tanda [x] | Habit ditampilkan dengan tanda [x] | pass |
| T9 | R2 | list (habit belum selesai) | Habit ditampilkan dengan tanda [ ] | Habit ditampilkan dengan tanda [ ] | pass |
| T10 | R3 | done 1 | Habit 1 ditandai selesai: Baca buku | Habit 1 ditandai selesai: Baca buku | pass |
| T11 | R3 | done 2 | Habit 2 ditandai selesai: Olahraga | Habit 2 ditandai selesai: Olahraga | pass |
| T12 | R3 | done 99 | Habit tidak ditemukan | Habit tidak ditemukan | pass |
| T13 | R3 | done 0 | Habit tidak ditemukan | Habit tidak ditemukan | pass |
| T14 | R3 | done abc | Silakan masukkan nomor yang valid | Silakan masukkan nomor yang valid | pass |
| T15 | R3 | done -1 | Silakan masukkan nomor yang valid | Silakan masukkan nomor yang valid | pass |
| T16 | R3 | done | Silakan masukkan nomor yang valid | Silakan masukkan nomor yang valid | pass |
| T17 | R3 | done 1 (sudah selesai) | Habit ini sudah diselesaikan hari ini | Habit ini sudah diselesaikan hari ini | pass |
| T18 | R4 | progress (tanpa habit) | Tidak ada habit untuk dipantau hari ini | Tidak ada habit untuk dipantau hari ini | pass |
| T19 | R4 | progress (0 dari 2 selesai) | Progres hari ini: 0/2 habit selesai (0%) | Progres hari ini: 0/2 habit selesai (0%) | pass |
| T20 | R4 | progress (1 dari 2 selesai) | Progres hari ini: 1/2 habit selesai (50%) | Progres hari ini: 1/2 habit selesai (50%) | pass |
| T21 | R4 | progress (2 dari 2 selesai) | Progres hari ini: 2/2 habit selesai (100%) | Progres hari ini: 2/2 habit selesai (100%) | pass |
| T22 | R5 | delete 1 | Habit dihapus: Baca buku | Habit dihapus: Baca buku | pass |
| T23 | R5 | delete 99 | Habit tidak ditemukan | Habit tidak ditemukan | pass |
| T24 | R5 | delete 0 | Habit tidak ditemukan | Habit tidak ditemukan | pass |
| T25 | R5 | delete abc | Silakan masukkan nomor yang valid | Silakan masukkan nomor yang valid | pass |
| T26 | R5 | delete (tanpa nomor) | Silakan masukkan nomor yang valid | Silakan masukkan nomor yang valid | pass |
| T27 | R5 | delete (tanpa habit) | Tidak ada habit yang bisa dihapus | Tidak ada habit yang bisa dihapus | pass |
| T28 | R1 | ADD Baca buku | Habit 1 ditambahkan: Baca buku | Habit 1 ditambahkan: Baca buku | pass |
| T29 | - | hello | Perintah tidak dikenal. Ketik 'help' untuk melihat daftar perintah | Perintah tidak dikenal. Ketik 'help' untuk melihat daftar perintah | pass |
| T30 | R1-R5 | Restart aplikasi lalu jalankan list | Data habit tetap tersimpan dan ditampilkan kembali | Data habit tetap tersimpan dan ditampilkan kembali | pass |
| T31 | R3 | done 999999 | Habit tidak ditemukan | Habit tidak ditemukan | pass |
| T32 | - | help | Daftar perintah ditampilkan | Daftar perintah ditampilkan | pass |

## Summary
32 test cases. Run 1: 32 pass, 0 fail.