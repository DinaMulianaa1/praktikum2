# Analisis Data Nilai Mahasiswa Menggunakan List, Tuple, dan Dictionary

# Data mahasiswa disimpan dalam list.
# Setiap mahasiswa berupa dictionary.
# Nilai mata kuliah disimpan dalam tuple.

mahasiswa = [
    {
        "nama": "Andi",
        "nim": "231001",
        "nilai": (
            ("Matematika", 85),
            ("Bahasa Indonesia", 78),
            ("Pemrograman", 90)
        )
    },
    {
        "nama": "Budi",
        "nim": "231002",
        "nilai": (
            ("Matematika", 88),
            ("Bahasa Indonesia", 80),
            ("Pemrograman", 84)
        )
    },
    {
        "nama": "Citra",
        "nim": "231003",
        "nilai": (
            ("Matematika", 92),
            ("Bahasa Indonesia", 89),
            ("Pemrograman", 95)
        )
    }
]

print("=" * 50)
print("DATA NILAI MAHASISWA")
print("=" * 50)

# 1. Menampilkan seluruh data mahasiswa
for mhs in mahasiswa:
    print(f"\nNama : {mhs['nama']}")
    print(f"NIM  : {mhs['nim']}")
    print("Nilai Mata Kuliah:")

    total = 0
    jumlah_mapel = len(mhs["nilai"])

    for mata_kuliah, nilai in mhs["nilai"]:
        print(f"- {mata_kuliah:20} : {nilai}")
        total += nilai

    # 2. Menghitung rata-rata tiap mahasiswa
    rata_rata = total / jumlah_mapel
    mhs["rata_rata"] = rata_rata

    print(f"Rata-rata            : {rata_rata:.2f}")

# 3. Menentukan mahasiswa dengan rata-rata tertinggi
tertinggi = max(mahasiswa, key=lambda x: x["rata_rata"])

print("\n" + "=" * 50)
print("MAHASISWA DENGAN NILAI RATA-RATA TERTINGGI")
print("=" * 50)
print(f"Nama       : {tertinggi['nama']}")
print(f"NIM        : {tertinggi['nim']}")
print(f"Rata-rata  : {tertinggi['rata_rata']:.2f}")
