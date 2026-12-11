# Use Cases: Habitly

![Use Case Diagram](use_case_diagram.png)

## UC1: Menambahkan _Habit_ (Add Habit)
- **Pengguna (Actor):** User
- **Kebutuhan (Requirement):** R1
- **Langkah utama:**
  1. Pengguna mengetik `add <nama kebiasaan>`
  2. Aplikasi mengecek nama _habit_ tersebut.
  3. Aplikasi menyimpan _habit_ baru.
  4. Aplikasi menampilkan pesan konfirmasi (berhasil).
- **Jika input salah:**
  - Nama habit kosong: aplikasi menampilkan `"Nama habit tidak boleh kosong"`.

## UC2: Melihat Daftar _Habit_ (List Habits)
- **Pengguna (Actor):** User
- **Kebutuhan (Requirement):** R2
- **Langkah utama:**
  1. Pengguna mengetik `"list"`.
  2. Aplikasi mengambil semua data _habit_ yang tersimpan.
  3. Aplikasi menampilkan daftar _habit_ beserta statusnya (sudah selesai atau belum).
  4. Aplikasi menampilkan pesan jika belum ada _habit_ yang tersimpan.
- **Jika input salah:**
  - Tidak ada _habit_ dalam daftar: aplikasi menampilkan `"Tidak ada habit yang ditemukan"`.

## UC3: Menandai _Habit_ Sudah Selesai (Mark Habit as Completed)
- **Pengguna (Actor):** User
- **Kebutuhan (Requirement):** R3
- **Langkah utama:**
  1. Pengguna mengetik `"done <nomor>"`.
  2. Aplikasi mengecek apakah nomor _habit_ tersebut ada.
  3. Aplikasi menandai _habit_ yang dipilih sebagai "selesai" untuk hari ini.
  4. Aplikasi menyimpan perubahan data _habit_.
  5. Aplikasi menampilkan pesan konfirmasi.
- **Jika input salah:**
  - Nomor _habit_ tidak ada: aplikasi menampilkan `"Habit tidak ditemukan"`.
  - Input bukan angka: aplikasi menampilkan `"Silakan masukkan nomor yang valid"`.
  - _Habit_ sudah ditandai selesai hari ini: aplikasi menampilkan `"Habit ini sudah diselesaikan hari ini"`.

## UC4: Melihat Progres Harian (View Daily Progress)
- **Pengguna (Actor):** User
- **Kebutuhan (Requirement):** R4
- **Langkah utama:**
  1. Pengguna mengetik `"progress"`.
  2. Aplikasi mengambil semua data _habit_ yang tersimpan.
  3. Aplikasi menghitung jumlah _habit_ yang sudah diselesaikan hari ini.
  4. Aplikasi menghitung persentase penyelesaian hari ini.
  5. Aplikasi menampilkan jumlah _habit_ yang selesai, total semua _habit_, dan persentase progresnya.
- **Jika input salah:**
  - Tidak ada _habit_: aplikasi menampilkan `"Tidak ada habit untuk dipantau hari ini"`.

## UC5: Menghapus _Habit_ (Delete Habit)
- **Pengguna (Actor):** User
- **Kebutuhan (Requirement):** R5
- **Langkah utama:**
  1. Pengguna mengetik `"delete <nomor>"`.
  2. Aplikasi mengecek apakah nomor _habit_ tersebut ada.
  3. Aplikasi menghapus _habit_ yang dipilih dari daftar.
  4. Aplikasi menyimpan perubahan data _habit_.
  5. Aplikasi menampilkan pesan konfirmasi.
- **Jika input salah:**
  - Nomor _habit_ tidak ada: aplikasi menampilkan `"Habit tidak ditemukan"`.
  - Input bukan angka: aplikasi menampilkan `"Silakan masukkan nomor yang valid"`.
  - Tidak ada _habit_: aplikasi menampilkan `"Tidak ada habut yang bisa dihapus"`.
