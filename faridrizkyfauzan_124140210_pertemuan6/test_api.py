# Script pengujian REST API Pertemuan 6
#
# Menguji seluruh endpoint (Mahasiswa + Matakuliah) dan mencetak hasilnya
# dalam format yang mudah dibaca (cocok untuk dokumentasi/screenshot).
#
# Cara pakai:
#   1. Pastikan server Pyramid sudah berjalan:  pserve development.ini
#   2. Jalankan dari root folder proyek:        python test_api.py
#
# Butuh paket `requests`:  pip install requests
import json
import sys

import requests

BASE = "http://localhost:6543"
hasil_uji = []


def garis(char="=", n=74):
    """Mencetak garis pemisah sepanjang n karakter."""
    print(char * n)


def uji(judul, method, path, payload=None):
    """Menjalankan satu request HTTP dan mencetak hasil lengkapnya."""
    garis()
    print(f"{judul}")
    garis("-")
    print(f"  curl -X {method} {BASE}{path}")
    if payload is not None:
        print('    -H "Content-Type: application/json"')
        print(f"    -d '{json.dumps(payload)}'")
    print()

    url = BASE + path
    if method == "GET":
        resp = requests.get(url, timeout=10)
    elif method == "POST":
        resp = requests.post(url, json=payload, timeout=10)
    elif method == "PUT":
        resp = requests.put(url, json=payload, timeout=10)
    elif method == "DELETE":
        resp = requests.delete(url, timeout=10)
    else:
        raise ValueError(f"Method tidak didukung: {method}")

    print(f"  HTTP Status: {resp.status_code}")
    try:
        print("  Body:")
        print(json.dumps(resp.json(), indent=2, ensure_ascii=False))
    except ValueError:
        print("  Body:", resp.text[:300])
    hasil_uji.append((judul, method, path, resp.status_code))
    print()


# ============================================================================
# BAGIAN A - MAHASISWA
# ============================================================================
garis("#")
print("BAGIAN A - REST API MAHASISWA")
garis("#")
print()

uji("1. READ ALL - Ambil seluruh mahasiswa", "GET", "/api/mahasiswa")
uji("2. READ ONE - Ambil mahasiswa ID 1", "GET", "/api/mahasiswa/1")
uji(
    "3. CREATE - Tambah mahasiswa baru",
    "POST",
    "/api/mahasiswa",
    {
        "nim": "67890",
        "nama": "Ahmad Fadli",
        "jurusan": "Teknik Elektro",
        "tanggal_lahir": "2001-11-05",
        "alamat": "Jl. Mawar No. 10, Surabaya",
    },
)
uji(
    "4. VALIDASI - POST tanpa field nim (harus 400)",
    "POST",
    "/api/mahasiswa",
    {"nama": "Mahasiswa Tanpa NIM", "jurusan": "Informatika"},
)
uji(
    "5. UPDATE - Ubah jurusan & alamat mahasiswa ID 1",
    "PUT",
    "/api/mahasiswa/1",
    {
        "jurusan": "Informatika Medis",
        "alamat": "Jl. Dipati Ukur No. 88, Bandung",
    },
)
uji("6. DELETE - Hapus mahasiswa ID 3", "DELETE", "/api/mahasiswa/3")
uji(
    "7. NOT FOUND - Ambil kembali mahasiswa ID 3 (harus 404)",
    "GET",
    "/api/mahasiswa/3",
)

# ============================================================================
# BAGIAN B - MATAKULIAH (TUGAS)
# ============================================================================
garis("#")
print("BAGIAN B - REST API MATAKULIAH (TUGAS PERTEMUAN 6)")
garis("#")
print()

uji("8. READ ALL - Ambil seluruh mata kuliah", "GET", "/api/matakuliah")
uji("9. READ ONE - Ambil mata kuliah ID 1", "GET", "/api/matakuliah/1")
uji(
    "10. CREATE - Tambah mata kuliah baru",
    "POST",
    "/api/matakuliah",
    {
        "kode_mk": "IF5010",
        "nama_mk": "Pemrograman Web Lanjut",
        "sks": 3,
        "semester": 5,
    },
)
uji(
    "11. VALIDASI - POST tanpa field sks (harus 400)",
    "POST",
    "/api/matakuliah",
    {"kode_mk": "IF6010", "nama_mk": "Tanpa SKS", "semester": 6},
)
uji(
    "12. VALIDASI - POST sks negatif (harus 400)",
    "POST",
    "/api/matakuliah",
    {"kode_mk": "IF6020", "nama_mk": "SKS Negatif", "sks": -3, "semester": 6},
)
uji(
    "13. VALIDASI - POST kode_mk duplikat (harus 400)",
    "POST",
    "/api/matakuliah",
    {"kode_mk": "IF2110", "nama_mk": "Duplikat", "sks": 3, "semester": 3},
)
uji(
    "14. UPDATE - Ubah sks & nama mata kuliah ID 1",
    "PUT",
    "/api/matakuliah/1",
    {"nama_mk": "Pemrograman Web (Lanjut)", "sks": 4},
)
uji("15. DELETE - Hapus mata kuliah ID 5", "DELETE", "/api/matakuliah/5")
uji(
    "16. NOT FOUND - Ambil kembali mata kuliah ID 5 (harus 404)",
    "GET",
    "/api/matakuliah/5",
)

# ============================================================================
# RINGKASAN
# ============================================================================
garis("#")
print("RINGKASAN HASIL PENGUJIAN")
garis("#")
print()
print(f"  {'No':<4}{'Method':<9}{'Path':<28}{'Status':<8}Keterangan")
garis("-")
sukses = 0
for i, (judul, method, path, status) in enumerate(hasil_uji, start=1):
    if status in (200, 201):
        sukses += 1
        tanda = "OK"
    else:
        tanda = "expected"
    print(f"  {i:<4}{method:<9}{path:<28}{status:<8}{tanda}")
garis("-")
print(f"  Total request: {len(hasil_uji)} | Sukses (2xx): {sukses}")
garis("#")

sys.exit(0)
