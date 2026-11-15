# Pertemuan 6 - Pyramid Framework

Topik pertemuan ini adalah **Pyramid Framework** — membangun aplikasi **RESTful
API CRUD** dengan PostgreSQL, SQLAlchemy ORM, dan Alembic, sebagai lanjutan dari
Python OOP (Pertemuan 5). Pengumpulan berisi modul **Mahasiswa** hasil praktikum
dan modul **Matakuliah** sebagai tugas.

| | |
|---|---|
| Nama | Farid Rizky Fauzan |
| NIM | 124140210 |
| Kelas | RA |
| Praktikum | Pemrograman Web - Teknik Informatika ITERA |

---

## Deskripsi Aplikasi

Aplikasi RESTful API untuk mengelola **data mahasiswa** dan **data mata kuliah**
pada satu server Pyramid (Waitress, port `6543`). Seluruh endpoint mengembalikan
JSON dan memakai status code HTTP yang tepat.

### Fitur

| Modul | Endpoint | Method | Fungsi |
|---|---|---|---|
| Mahasiswa | `/api/mahasiswa` | GET | Ambil seluruh mahasiswa |
| Mahasiswa | `/api/mahasiswa/{id}` | GET | Ambil satu mahasiswa (404 jika tidak ada) |
| Mahasiswa | `/api/mahasiswa` | POST | Tambah mahasiswa (validasi field wajib) |
| Mahasiswa | `/api/mahasiswa/{id}` | PUT | Perbarui mahasiswa |
| Mahasiswa | `/api/mahasiswa/{id}` | DELETE | Hapus mahasiswa |
| Matakuliah | `/api/matakuliah` | GET | Ambil seluruh mata kuliah |
| Matakuliah | `/api/matakuliah/{id}` | GET | Ambil satu mata kuliah (404 jika tidak ada) |
| Matakuliah | `/api/matakuliah` | POST | Tambah mata kuliah (validasi `sks`/`semester`) |
| Matakuliah | `/api/matakuliah/{id}` | PUT | Perbarui mata kuliah |
| Matakuliah | `/api/matakuliah/{id}` | DELETE | Hapus mata kuliah |

### Status Code yang Ditangani

- `200 OK` — request berhasil (GET/POST/PUT/DELETE)
- `400 Bad Request` — field wajib kosong, `sks`/`semester` nol/negatif,
  format tanggal salah, atau `kode_mk` duplikat
- `404 Not Found` — ID yang diminta tidak ada di database

---

## Struktur Folder

```
faridrizkyfauzan_124140210_pertemuan6/
├── development.ini             # Konfigurasi server dev + koneksi PostgreSQL
├── production.ini              # Konfigurasi deployment
├── setup.py                    # Metadata & dependensi package
├── test_api.py                 # Script pengujian 16 request ke semua endpoint
├── README.md
├── .gitignore                  # venv/, __pycache__/, *.sqlite dikecualikan
├── screenshots/                # Bukti eksekusi (cURL/HTTP client + psql)
└── pyramid_mahasiswa/
    ├── __init__.py             # Entry point WSGI (Configurator + scan)
    ├── routes.py               # URL Dispatch seluruh endpoint
    ├── alembic/
    │   ├── env.py
    │   └── versions/
    │       ├── 20261112_create_mahasiswa_table.py
    │       └── 20261112_create_matakuliah_table.py
    ├── models/
    │   ├── __init__.py         # Engine, session factory, request.dbsession
    │   ├── meta.py             # Declarative Base
    │   ├── mahasiswa.py        # Model ORM Mahasiswa + to_dict()
    │   └── matakuliah.py       # Model ORM Matakuliah + to_dict()
    ├── scripts/
    │   └── initialize_db.py    # Seeding 2 mahasiswa + 4 mata kuliah
    └── views/
        ├── default.py          # Halaman home
        ├── mahasiswa.py        # CRUD mahasiswa
        └── matakuliah.py       # CRUD matakuliah
```

---

## Instalasi & Menjalankan

### 1. Prasyarat

- **Python 3.10+** (`python --version`)
- **PostgreSQL** — praktikum ini memakai PostgreSQL 16 (container Docker pada
  port `5433` agar tidak bentrok dengan PostgreSQL lokal di port `5432`)

### 2. Siapkan Database PostgreSQL

```bash
# Jalankan PostgreSQL di container (port host 5433 -> container 5432)
docker run -d --name paw_pg6 \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=pyramid_mahasiswa \
  -p 5433:5432 postgres:16

# Buat user aplikasi + hak akses
docker exec -i paw_pg6 psql -U postgres -d postgres \
  -c "CREATE USER pyramid_user WITH ENCRYPTED PASSWORD 'pyramid_pass';"
docker exec -i paw_pg6 psql -U postgres -d postgres \
  -c "GRANT ALL PRIVILEGES ON DATABASE pyramid_mahasiswa TO pyramid_user;"
docker exec -i paw_pg6 psql -U postgres -d pyramid_mahasiswa \
  -c "GRANT ALL ON SCHEMA public TO pyramid_user;"
```

> Jika memakai PostgreSQL lokal, cukup jalankan perintah SQL yang sama di
> `psql -U postgres` dan sesuaikan port pada `development.ini` menjadi `5432`.

### 3. Virtual Environment & Dependensi

```bash
cd faridrizkyfauzan_124140210_pertemuan6
python -m venv venv

# Windows PowerShell
venv\Scripts\Activate.ps1
# Windows CMD:  venv\Scripts\activate.bat
# macOS/Linux:  source venv/bin/activate

pip install --upgrade pip "setuptools<81"
pip install -e ".[testing]"
pip install psycopg2-binary requests
```

> `setuptools<81` diperlukan karena Pyramid 1.10 masih memakai `pkg_resources`.

### 4. Migrasi Database & Seeding

```bash
# Terapkan kedua revisi migrasi (mahasiswa lalu matakuliah)
alembic -c development.ini upgrade head

# Cek revisi aktif -> b2c3d4e5f6a7 (head)
alembic -c development.ini current

# Masukkan data awal: 2 mahasiswa + 4 mata kuliah
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
```

### 5. Jalankan Server

```bash
pserve development.ini --reload
# Server aktif di http://localhost:6543
```

### 6. Uji Seluruh Endpoint

```bash
# Di terminal kedua (server tetap berjalan)
python test_api.py
```

`test_api.py` menjalankan 16 request (10 berhasil `2xx`, 6 error `400/404`
sesuai ekspektasi) dan mencetak ringkasan di akhir.

Contoh pengujian manual dengan cURL:

```bash
curl -X GET    http://localhost:6543/api/matakuliah
curl -X GET    http://localhost:6543/api/matakuliah/1

curl -X POST   http://localhost:6543/api/matakuliah \
  -H "Content-Type: application/json" \
  -d "{\"kode_mk\":\"IF5010\",\"nama_mk\":\"Pemrograman Web Lanjut\",\"sks\":3,\"semester\":5}"

curl -X PUT    http://localhost:6543/api/matakuliah/1 \
  -H "Content-Type: application/json" \
  -d "{\"nama_mk\":\"Pemrograman Web (Lanjut)\",\"sks\":4}"

curl -X DELETE http://localhost:6543/api/matakuliah/5
```

---

## Detail Implementasi

### Model & Migrasi (bobot 30%)

**`models/mahasiswa.py`** — tabel `mahasiswa`:
`id` (PK autoincrement), `nim` (unique, not null), `nama`, `jurusan`,
`tanggal_lahir` (Date), `alamat`, plus method `to_dict()` yang memformat
`Date` menjadi string ISO `YYYY-MM-DD`.

**`models/matakuliah.py`** — tabel `matakuliah`:
`id` (PK autoincrement), `kode_mk` (unique, not null), `nama_mk` (not null),
`sks` (Integer, not null), `semester` (Integer, not null), plus `to_dict()`.

Kedua model didaftarkan di `models/__init__.py` agar metadata tabel dikenali
SQLAlchemy dan Alembic. Migrasi dibuat sebagai **dua berkas revisi terpisah**
dengan urutan revisi yang berantai:

| Berkas | Revision ID | Down Revision |
|---|---|---|
| `20261112_create_mahasiswa_table.py` | `a1b2c3d4e5f6` | `None` |
| `20261112_create_matakuliah_table.py` | `b2c3d4e5f6a7` | `a1b2c3d4e5f6` |

Seeding di `scripts/initialize_db.py` mengisi 2 mahasiswa (Budi Santoso,
Siti Aminah) dan 4 mata kuliah (IF2110 Pemrograman Web, IF3140 Basis Data,
IF2220 Struktur Data, IF4010 Kecerdasan Buatan).

### Routes & Views (bobot 40%)

`routes.py` mendaftarkan 10 route dengan predikat `request_method` eksplisit.
Predikat ini **wajib** karena `/api/mahasiswa` dipakai bersama oleh GET (list)
dan POST (add); tanpa predikat, Pyramid selalu mencocokkan route pertama
sehingga POST akan salah diarahkan ke view list.

Setiap view memakai `@view_config(route_name=..., renderer='json')` sehingga
nilai kembalian dictionary/list otomatis diserialisasi menjadi JSON.

**Validasi pada Matakuliah** (sesuai tips tugas):

- Keempat field `kode_mk`, `nama_mk`, `sks`, `semester` wajib ada & tidak kosong
- `sks` dan `semester` harus bilangan bulat **≥ 1** (menolak nol/negatif)
- `sks` maksimal 6, `semester` maksimal 14
- `kode_mk` unik — duplikat ditolak dengan `400 Bad Request`

### Dokumentasi & Kerapian (bobot 30%)

- Seluruh berkas yang dibuat diberi header identitas (Berkas/Topik/Nama/NIM/
  Kelas) dan docstring pada setiap fungsi penting.
- Kode lolos pemeriksaan **flake8** tanpa peringatan (PEP 8, maks 79 kolom):

```bash
flake8 pyramid_mahasiswa/models/mahasiswa.py \
       pyramid_mahasiswa/models/matakuliah.py \
       pyramid_mahasiswa/views/mahasiswa.py \
       pyramid_mahasiswa/views/matakuliah.py \
       pyramid_mahasiswa/routes.py \
       pyramid_mahasiswa/scripts/initialize_db.py test_api.py
# (tidak ada output = bersih)
```

---

## Tangkapan Layar

Bukti pengujian seluruh endpoint menggunakan HTTP client (`test_api.py`) yang
mencetak perintah cURL beserta status code dan body respons.

### 1. REST API Mahasiswa — READ & CREATE

Menampilkan `GET /api/mahasiswa` (seluruh data), `GET /api/mahasiswa/1`
(detail), dan `POST /api/mahasiswa` (tambah data baru dengan ID hasil
autoincrement).

![API Mahasiswa READ CREATE](screenshots/01-api-mahasiswa-read-create.png)

### 2. REST API Mahasiswa — Validasi, UPDATE & DELETE

Menampilkan `POST` tanpa field `nim` (400), `PUT` mengubah jurusan & alamat
(200), `DELETE` (200), dan `GET` data yang sudah dihapus (404).

![API Mahasiswa UPDATE DELETE](screenshots/02-api-mahasiswa-update-delete.png)

### 3. REST API Matakuliah (Tugas) — CRUD Lengkap

Menampilkan validasi field wajib (400), `sks` negatif (400), `kode_mk`
duplikat (400), `PUT` mengubah nama & SKS (200), `DELETE` (200), `GET` data
terhapus (404), serta **ringkasan 16 request** di bagian bawah.

![API Matakuliah](screenshots/03-api-matakuliah.png)

### 4. Struktur Tabel PostgreSQL & Versi Migrasi Alembic

Bukti `alembic current` menunjukkan revisi `b2c3d4e5f6a7 (head)`, serta
`\d mahasiswa` dan `\d matakuliah` menampilkan kolom, tipe data, constraint
`PRIMARY KEY` & `UNIQUE` yang dihasilkan migrasi.

![Struktur database](screenshots/04-struktur-database.png)

---

## Catatan

- `.gitignore` mengecualikan `venv/`, `__pycache__/`, `*.pyc`, `*.sqlite`, dan
  berkas `.egg-info/` sehingga repository hanya berisi kode sumber.
- Kredensial database di `development.ini` bersifat lokal untuk praktikum;
  pada proyek produksi sebaiknya dipindahkan ke environment variable.
