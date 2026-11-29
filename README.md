# pemrograman_web_itera_124140210

Repository praktikum Pemrograman Web ITERA.

## Identitas
- **Nama Lengkap**: Farid Rizky Fauzan
- **NIM**: 124140210
- **Kelas Praktikum**: RA

## Daftar Pertemuan
| Pertemuan | Folder | Isi |
|---|---|---|
| 1 | [faridrizkyfauzan_124140210_pertemuan1](faridrizkyfauzan_124140210_pertemuan1) | Tugas Mini POS + folder `modul/` (praktikum & latihan JavaScript Dasar) |
| 2 | [faridrizkyfauzan_124140210_pertemuan2](faridrizkyfauzan_124140210_pertemuan2) | Praktikum JS Next Gen (12 demo ES6+) + Tugas Personal Student Dashboard |
| 3 | [faridrizkyfauzan_124140210_pertemuan3](faridrizkyfauzan_124140210_pertemuan3) | Praktikum React Basics (7 topik interaktif) + Tugas Aplikasi Manajemen Buku |
| 4 | [faridrizkyfauzan_124140210_pertemuan4](faridrizkyfauzan_124140210_pertemuan4) | Praktikum Python Dasar (6 topik + 6 latihan) + Tugas BMI, Nilai Mahasiswa & Modul Matematika |
| 5 | [faridrizkyfauzan_124140210_pertemuan5](faridrizkyfauzan_124140210_pertemuan5) | Praktikum Python OOP (7 berkas hands-on) + Tugas Sistem Manajemen Perpustakaan |
| 6 | [faridrizkyfauzan_124140210_pertemuan6](faridrizkyfauzan_124140210_pertemuan6) | Praktikum Pyramid Framework (setup, ORM, Alembic, views, routes) + Tugas REST API Manajemen Matakuliah |
| 7 | [faridrizkyfauzan_124140210_pertemuan7](faridrizkyfauzan_124140210_pertemuan7) | Basis Data: SQLAlchemy, Alembic & Pyramid - REST API Category-Product (2 model berelasi, CRUD, Service Layer, Unit Tests) |

## 🔗 Coba Langsung

Aplikasi di repository ini **sudah dideploy** di GitHub Pages dan bisa
dibuka langsung tanpa install apa pun:

| Aplikasi | Pertemuan | Tautan Langsung |
|---|---|---|
| **Tugas** — Aplikasi Manajemen Buku | 3 | <https://zann06.github.io/pemrograman_web_itera_124140210/faridrizkyfauzan_124140210_pertemuan3/02-tugas-manajemen-buku/dist/index.html> |
| **Praktikum** — 7 Topik React | 3 | <https://zann06.github.io/pemrograman_web_itera_124140210/faridrizkyfauzan_124140210_pertemuan3/01-praktikum-react-basics/dist/index.html> |
| **Tugas** — Personal Student Dashboard | 2 | <https://zann06.github.io/pemrograman_web_itera_124140210/faridrizkyfauzan_124140210_pertemuan2/02-tugas-personal-dashboard/index.html> |
| **Praktikum** — Demo Lab 12 Fitur ES6+ | 2 | <https://zann06.github.io/pemrograman_web_itera_124140210/faridrizkyfauzan_124140210_pertemuan2/01-praktikum-js-nextgen/index.html> |
| **Repository** | - | <https://github.com/zann06/pemrograman_web_itera_124140210> |

> **Catatan:**
> - Widget cuaca & kutipan (Pertemuan 2) membutuhkan koneksi internet.
> - Data tugas/catatan/buku disimpan di `localStorage` browser masing-masing,
>   jadi data Anda tidak bercampur dengan pengunjung lain.
> - Dua aplikasi Pertemuan 3 memakai **Vite**, jadi yang disajikan GitHub Pages
>   adalah hasil `npm run build` yang ikut di-commit di folder `dist/`.

---

# Pertemuan 7 - Basis Data: SQLAlchemy, Alembic & Pyramid

**REST API untuk manajemen Kategori dan Produk** dengan relasi database one-to-many, menggunakan PostgreSQL, SQLAlchemy ORM, Alembic migration, Marshmallow validation, Service Layer pattern, dan pytest unit testing.

## Deskripsi

Aplikasi backend REST API sistem manajemen produk dengan fitur:
- **2 Model Berelasi**: `Category` (1) → `Product` (many) menggunakan ForeignKey dan relationship()
- **CRUD Lengkap**: 10 endpoints (5 category + 5 product) dengan Create, Read, Update, Soft Delete
- **Validasi Data**: Marshmallow schema untuk input validation dan serialization
- **Service Layer**: Pemisahan logika bisnis dari views untuk maintainability
- **Database Migration**: Alembic untuk version control skema database
- **Unit Testing**: 9 unit tests dengan pytest (4 category + 5 product tests)
- **CORS Support**: Header CORS untuk integrasi dengan frontend React

## Relasi Database (ERD)

```
┌─────────────────────┐           ┌─────────────────────┐
│    categories       │           │      products       │
├─────────────────────┤           ├─────────────────────┤
│ id (PK)             │◄──────────│ id (PK)             │
│ name (unique)       │    1:N    │ name                │
│ description         │           │ description         │
│ is_active           │           │ price               │
│ created_at          │           │ sku (unique)        │
│ updated_at          │           │ stock               │
└─────────────────────┘           │ is_active           │
                                  │ category_id (FK)    │
                                  │ created_at          │
                                  │ updated_at          │
                                  └─────────────────────┘
```

**Relasi**: One-to-Many (1 kategori memiliki banyak produk)  
**Foreign Key**: `products.category_id` → `categories.id`  
**Cascade**: `all, delete-orphan` (soft delete kategori akan soft delete produk terkait)

## Quick Start

```bash
# 1. Setup & install dependencies
cd faridrizkyfauzan_124140210_pertemuan7
python -m venv venv
venv\Scripts\activate  # Windows
pip install -e ".[testing]"

# 2. Setup PostgreSQL database
psql -U postgres
CREATE DATABASE pertemuan7_db;
\q

# 3. Jalankan migrasi & seeding
alembic upgrade head
python -m category_product_api.scripts.initialize_db

# 4. Run server (http://localhost:6543)
pserve development.ini

# 5. Test endpoints
curl http://localhost:6543/
curl http://localhost:6543/api/v1/categories
curl http://localhost:6543/api/v1/products

# 6. Run unit tests
pytest -v
# Expected: 9 passed
```

> Butuh **Python 3.10+** dan **PostgreSQL 15+**. Environment variables dikonfigurasi di file `.env`.

## Struktur Folder

```
faridrizkyfauzan_124140210_pertemuan7/
├── alembic.ini                     # Konfigurasi Alembic migration
├── development.ini                 # Konfigurasi aplikasi Pyramid (dev)
├── pytest.ini                      # Konfigurasi pytest
├── setup.py                        # Package installation & dependencies
├── .env                            # Database credentials (PostgreSQL)
├── .gitignore
├── README.md
├── screenshots/                    # Bukti eksekusi
└── category_product_api/           # Main application package
    ├── __init__.py                 # Entry point (main config, CORS)
    ├── routes.py                   # Route definitions (10 routes)
    ├── models/                     # SQLAlchemy ORM Models
    │   ├── __init__.py             # Model registration, session factory
    │   ├── meta.py                 # Base metadata & naming convention
    │   ├── base.py                 # BaseModel (id, timestamps)
    │   ├── category.py             # Model Category (one-to-many)
    │   └── product.py              # Model Product (many-to-one)
    ├── schemas/                    # Marshmallow Validation Schemas
    │   ├── category.py             # 3 schemas (full, create, update)
    │   └── product.py              # 3 schemas (full, create, update)
    ├── services/                   # Service Layer (Business Logic)
    │   ├── category.py             # CategoryService (7 methods)
    │   └── product.py              # ProductService (7 methods)
    ├── views/                      # API Endpoints (Controllers)
    │   ├── home.py                 # GET / (API info)
    │   ├── cors.py                 # OPTIONS handler (CORS)
    │   ├── category.py             # 6 category endpoints
    │   └── product.py              # 5 product endpoints
    ├── alembic/                    # Alembic Migration Files
    │   ├── env.py                  # Alembic environment config
    │   └── versions/               # Migration history
    │       └── 001_initial_create_category_and_product_tables.py
    └── scripts/                    # Utility Scripts
        └── initialize_db.py        # Database seeding (3 categories + 5 products)
└── tests/                          # Unit & Functional Tests
    ├── conftest.py                 # Pytest fixtures
    ├── test_category.py            # 4 unit tests (category)
    └── test_product.py             # 5 unit tests (product + relationship)
```

## API Endpoints

### Category Endpoints (6 routes)

| Method | Endpoint | Deskripsi | Response |
|--------|----------|-----------|----------|
| `GET` | `/api/v1/categories` | Get semua kategori aktif | `200 OK` + array |
| `POST` | `/api/v1/categories` | Buat kategori baru | `201 Created` + object |
| `GET` | `/api/v1/categories/{id}` | Get detail kategori | `200 OK` + object |
| `PUT` | `/api/v1/categories/{id}` | Update kategori | `200 OK` + object |
| `DELETE` | `/api/v1/categories/{id}` | Soft delete kategori | `204 No Content` |
| `GET` | `/api/v1/categories/{id}/products` | Get produk dalam kategori | `200 OK` + array |

### Product Endpoints (5 routes)

| Method | Endpoint | Deskripsi | Response |
|--------|----------|-----------|----------|
| `GET` | `/api/v1/products` | Get semua produk aktif | `200 OK` + array |
| `POST` | `/api/v1/products` | Buat produk baru | `201 Created` + object |
| `GET` | `/api/v1/products/{id}` | Get detail produk | `200 OK` + object |
| `PUT` | `/api/v1/products/{id}` | Update produk | `200 OK` + object |
| `DELETE` | `/api/v1/products/{id}` | Soft delete produk | `204 No Content` |

**Validasi otomatis via Marshmallow:**
- `name`: 2-100 karakter (required)
- `price`: minimal 0.01 (required)
- `sku`: 3-50 karakter unique (required)
- `category_id`: harus valid & aktif (required untuk product)

## Pemenuhan Requirements

| Requirement | Status | Detail |
|-------------|--------|--------|
| ✅ 2 model berelasi | **DONE** | Category (1) → Product (many) dengan ForeignKey |
| ✅ CRUD lengkap | **DONE** | 10 endpoints (5 category + 5 product) |
| ✅ Marshmallow validation | **DONE** | 6 schemas dengan validasi ketat |
| ✅ Service layer | **DONE** | Business logic terpisah dari views |
| ✅ Alembic migration | **DONE** | Migration file + env.py configured |
| ✅ Unit tests (min. 2) | **DONE** | **9 tests PASSED** (pytest) |
| ✅ Dokumentasi | **DONE** | README 500+ baris dengan ERD |

## Arsitektur & Design Pattern

**1. MVC Pattern (Modified untuk REST API)**
- **Models** (`models/`): SQLAlchemy ORM - definisi tabel dan relasi
- **Views** (`views/`): Controllers - handle HTTP request/response
- **Schemas** (`schemas/`): Marshmallow - validasi data input/output
- **Services** (`services/`): Business Logic Layer - operasi CRUD

**2. Service Layer Pattern**
- Semua logika bisnis berada di `services/` untuk reusability dan testability
- Views hanya handle HTTP layer, tidak ada query SQLAlchemy langsung

**3. Soft Delete Pattern**
- Menggunakan flag `is_active` (Boolean) untuk soft delete
- Data tidak dihapus permanen, riwayat tetap tersimpan untuk audit trail

**4. Repository Pattern (via Service Layer)**
- Service methods abstraksi database operations
- Memudahkan testing dan maintenance

📖 Dokumentasi lengkap: [`faridrizkyfauzan_124140210_pertemuan7/README.md`](faridrizkyfauzan_124140210_pertemuan7/README.md)

### Tangkapan Layar — Pertemuan 7

| Alembic Migration & Database Seeding | GET API Testing (Categories & Products) |
|---|---|
| ![Migration & Seeding](faridrizkyfauzan_124140210_pertemuan7/screenshots/01-migration-seeding.png) | ![GET Endpoints](faridrizkyfauzan_124140210_pertemuan7/screenshots/02-get-endpoints.png) |

| POST API & Unit Tests (9 passed) |
|---|
| ![POST & Tests](faridrizkyfauzan_124140210_pertemuan7/screenshots/03-post-unittest.png) |

---

**Deadline Pertemuan 7**: Rabu, 9 Desember 2026 23:59 WIB  
**Form Submission RA**: https://forms.gle/J1dJrxXPGy1dtSs58
