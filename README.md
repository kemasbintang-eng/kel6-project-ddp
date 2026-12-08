# FindIt — Campus Lost & Found

Website sederhana untuk melaporkan barang hilang dan barang temuan di lingkungan kampus.

## Fitur utama

- Melaporkan barang **HILANG (LOST)** dan **DITEMUKAN (FOUND)**.
- Mengunggah foto JPG, PNG, atau WebP (maksimal 8 MB).
- Mencari laporan berdasarkan nama barang, deskripsi, dan lokasi.
- Menampilkan hingga tiga kemungkinan kecocokan dari laporan dengan tipe berlawanan.
- Menyimpan laporan dalam file JSON agar tetap ada setelah server dimulai ulang.
- Menitipkan barang temuan di pos satpam dan mencatat lokasinya.
- Menutup laporan setelah barang dikembalikan, ditemukan sendiri, atau dibatalkan.

## Menjalankan aplikasi (mode sederhana — direkomendasikan)

Gunakan Python 3.10 atau lebih baru di macOS atau Linux. Dari folder project:

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn web_app:app --reload
```

Buka <http://127.0.0.1:8000>. Biarkan terminal tetap berjalan selama demo. Hentikan server dengan `Ctrl+C`.

Data laporan disimpan di `data/items.json`; foto disimpan di `data/report-photos/`. Jangan menghapus folder `data` jika ingin mempertahankan laporan.

## Menyiapkan data contoh untuk presentasi

Jika database masih kosong, jalankan:

```bash
python seed_demo.py
```

Dua laporan contoh (LOST dan FOUND) akan ditambahkan agar bagian **Kemungkinan cocok** langsung terlihat. Script tidak mengubah database yang sudah berisi laporan. Untuk mengulang demo dari awal, hentikan server lalu hapus `data/items.json` dan folder `data/report-photos/` sebelum menjalankan seed lagi.

## Cara kerja pencocokan

1. Laporan **LOST** hanya dibandingkan dengan laporan **FOUND**, dan sebaliknya.
2. Jika kedua laporan memiliki embedding foto, sistem membandingkan kemiripan embedding DINOv2.
3. Jika embedding tidak tersedia, sistem menggunakan kategori, kata pada judul/deskripsi, dan lokasi.
4. Sistem menampilkan maksimal tiga kandidat. Hasil adalah **kemungkinan cocok**, bukan kepastian bahwa barang tersebut sama.

### Computer vision (opsional)

Mode dasar di atas tetap berjalan tanpa mengunduh model AI. Jika ingin mengaktifkan pencocokan visual DINOv2, pasang dependensi tambahan dan unduh model satu kali:

```bash
python -m pip install -r requirements-vision.txt
python -m src.photo_matching
```

Perintah kedua mengunduh DINOv2 Small ke `.model-cache/`. Setelah unduhan selesai, mulai ulang server. Saat dependensi atau model tidak tersedia, foto tetap dapat diunggah dan ditampilkan; pencocokan teks tetap digunakan.

## Skenario demo singkat

1. Kirim laporan **HILANG**: contoh “Tumbler hitam”, kategori “Botol / Tumbler”, lokasi “Perpustakaan”, ciri “Ada stiker bintang putih”.
2. Kirim laporan **DITEMUKAN** dengan kategori sama dan ciri yang relevan.
3. Tunjukkan bagian **Kemungkinan cocok** pada kartu laporan.
4. Buka **Perbarui status** pada laporan temuan dan pilih **Dititipkan ke satpam**.
5. Masukkan contoh lokasi “Pos Satpam Gerbang Utama”.
6. Tunjukkan status penitipan, lalu tutup laporan setelah barang dikembalikan.

Gunakan barang dan kontak contoh saat presentasi. Jangan tampilkan nomor telepon pribadi atau data pribadi sungguhan.

## Pengujian

```bash
python -m unittest discover -s tests -v
```

Tes menggunakan file penyimpanan sementara dan tidak mengubah laporan pengguna.

## Batasan demo

- Ini adalah sistem laporan kampus sederhana, bukan pelacakan lokasi atau object tracking real-time.
- Pencocokan foto menggunakan kemiripan visual gambar, bukan pengenalan identitas pemilik.
- Website ini belum memiliki akun/login dan papan laporan dapat diakses oleh siapa pun yang dapat membuka server.
