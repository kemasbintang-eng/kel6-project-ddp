"""Add two harmless sample reports for a quick classroom demo.

Run from the project folder with the virtual environment activated:
    python seed_demo.py

The script never overwrites an existing data file.
"""
from web_app import ItemCreate, load_items, store_report

if load_items():
    print("Data sudah berisi laporan. Tidak ada data yang diubah.")
else:
    store_report(ItemCreate(
        report_type="LOST",
        title="Tumbler stainless hitam",
        category="Botol / Tumbler",
        location="Perpustakaan Fasilkom",
        description="Tumbler hitam dengan stiker bintang putih di bagian bawah.",
        contact="Kontak demo pemilik: @pemilik-demo",
    ))
    store_report(ItemCreate(
        report_type="FOUND",
        title="Tumbler hitam ditemukan",
        category="Botol / Tumbler",
        location="Perpustakaan Fasilkom",
        description="Menemukan tumbler stainless warna hitam dengan stiker bintang putih.",
        contact="Kontak demo penemu: @penemu-demo",
    ))
    print("Dua laporan contoh berhasil ditambahkan.")
