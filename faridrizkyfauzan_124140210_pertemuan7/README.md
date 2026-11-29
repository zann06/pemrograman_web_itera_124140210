# Pertemuan 7 - Basis Data: SQLAlchemy, Alembic & Pyramid

REST API untuk manajemen **Kategori** dan **Produk** dengan relasi database one-to-many, menggunakan **PostgreSQL**, **SQLAlchemy ORM**, **Alembic migration**, **Marshmallow validation**, **Service Layer pattern**, dan **pytest unit testing**.

| | |
|---|---|
| Nama | Farid Rizky Fauzan |
| NIM | 124140210 |
| Kelas | RA |
| Praktikum | Pemrograman Web - Teknik Informatika ITERA |

---

## Deskripsi Proyek

Aplikasi backend REST API untuk sistem manajemen produk dengan fitur:

- **2 Model Berelasi**: `Category` (1) → `Product` (many) menggunakan `ForeignKey` dan `relationship()`
- **CRUD Lengkap**: Create, Read All, Read Detail, Update, Soft Delete untuk kedua entitas
- **Validasi Data**: Marshmallow schema untuk input validation dan serialization
- **Service Layer**: Pemisahan logika bisnis dari views untuk maintainability
- **Database Migration**: Alembic untuk version control skema database
- **Unit Testing**: pytest dengan coverage minimal 2 endpoint (category & product)
- **CORS Support**: Header CORS untuk integrasi dengan frontend React (bonus)

---

## Struktur Folder

```
faridrizkyfauzan_124140210_pertemuan7/
├── alembic.ini                     # Konfigurasi Alembic migration
├── development.ini                 # Konfigurasi aplikasi Pyramid (dev mode)
├── pytest.ini                      # Konfigurasi pytest
├── setup.py                        # Package installation & dependencies
├── .env                            # Environment variables (database credentials)
├── .gitignore
├── README.md
│
├── category_product_api/           # Main application package
│   ├── __init__.py                 # Entry point (main config, CORS)
│   ├── routes.py                   # Route definitions
│   │
│   ├── models/                     # SQLAlchemy ORM Models
│   │   ├── __init__.py             # Model registration, session factory
│   │   ├── meta.py                 # Base metadata & naming convention
│   │   ├── base.py                 # BaseModel (id, created_at, updated_at)
│   │   ├── category.py             # Model Category (one-to-many)
│   │   └── product.py              # Model Product (many-to-one)
│   │
│   ├── schemas/                    # Marshmallow Validation Schemas
│   │   ├── __init__.py
│   │   ├── category.py             # CategorySchema, CategoryCreateSchema, CategoryUpdateSchema
│   │   └── product.py              # ProductSchema, ProductCreateSchema, ProductUpdateSchema
│   │
│   ├── services/                   # Service Layer (Business Logic)
│   │   ├── __init__.py
│   │   ├── category.py             # CategoryService (CRUD operations)
│   │   └── product.py              # ProductService (CRUD operations)
│   │
│   ├── views/                      # API Endpoints (Controllers)
│   │   ├── __init__.py
│   │   ├── home.py                 # GET / (API info)
│   │   ├── cors.py                 # OPTIONS handler (preflight CORS)
│   │   ├── category.py             # Category endpoints (5 routes)
│   │   └── product.py              # Product endpoints (5 routes)
│   │
│   ├── alembic/                    # Alembic Migration Files
│   │   ├── env.py                  # Alembic environment config
│   │   ├── script.py.mako          # Migration template
│   │   ├── README
│   │   └── versions/               # Migration history (auto-generated)
│   │
│   └── scripts/                    # Utility Scripts
│       ├── __init__.py
│       └── initialize_db.py        # Database seeding script
│
└── tests/                          # Unit & Functional Tests
    ├── conftest.py                 # Pytest fixtures (dbsession, testapp)
    ├── test_category.py            # Unit tests untuk Category model & service
    ├── test_product.py             # Unit tests untuk Product model & service
    └── test_api.py                 # Functional tests untuk API endpoints
```

---

## Relasi Database

### ERD (Entity Relationship Diagram)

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

### Penjelasan Relasi

- **Relasi**: One-to-Many (1 kategori memiliki banyak produk)
- **Foreign Key**: `products.category_id` → `categories.id`
- **Cascade**: `all, delete-orphan` (soft delete kategori akan soft delete produk terkait)
- **Lazy Loading**: `select` (relasi dimuat saat diakses, bukan eager loading)

**Contoh Query:**
```python
# Ambil kategori beserta semua produknya
category = dbsession.get(Category, 1)
products = category.products  # Lazy load semua produk dalam kategori

# Ambil produk beserta kategorinya
product = dbsession.get(Product, 1)
category_name = product.category.name  # Akses relasi many-to-one
```

---

## Instalasi & Setup

### 1. Prerequisites

Pastikan sudah terinstal:
- **Python 3.10+** (`python --version`)
- **PostgreSQL 15+** atau Docker (`psql --version` atau `docker --version`)
- **Git** (`git --version`)

### 2. Clone Repository & Masuk ke Folder Pertemuan 7

```bash
git clone https://github.com/zann06/pemrograman_web_itera_124140210.git
cd pemrograman_web_itera_124140210/faridrizkyfauzan_124140210_pertemuan7
```

### 3. Buat Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -e ".[testing]"
```

### 5. Setup PostgreSQL Database

**Opsi A: PostgreSQL Lokal (via psql)**

```bash
# Windows (PowerShell)
psql -U postgres
CREATE DATABASE pertemuan7_db;
\q

# macOS/Linux
psql -U postgres -h localhost
CREATE DATABASE pertemuan7_db;
\q
```

**Opsi B: Docker (Recommended untuk Windows)**

```bash
docker run --name pg-pertemuan7 ^
  -e POSTGRES_USER=postgres ^
  -e POSTGRES_PASSWORD=postgres ^
  -e POSTGRES_DB=pertemuan7_db ^
  -p 5432:5432 -d postgres:15
```

### 6. Konfigurasi .env

File `.env` sudah tersedia dengan nilai default:

```ini
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
DB_NAME=pertemuan7_db
```

Sesuaikan jika kredensial PostgreSQL Anda berbeda.

### 7. Jalankan Migrasi Alembic

```bash
# Generate migration file (otomatis deteksi model)
alembic -c development.ini revision --autogenerate -m "Create category and product tables"

# Apply migration ke database
alembic -c development.ini upgrade head

# Verifikasi tabel sudah terbuat
psql -U postgres -h localhost -d pertemuan7_db -c "\dt"
```

Output yang diharapkan:
```
            List of relations
 Schema |      Name       | Type  |  Owner
--------+-----------------+-------+----------
 public | alembic_version | table | postgres
 public | categories      | table | postgres
 public | products        | table | postgres
```

### 8. Seed Database dengan Data Awal

```bash
python -m category_product_api.scripts.initialize_db
```

Output:
```
[SEED] Kategori ditambahkan: Elektronik
[SEED] Kategori ditambahkan: Fashion
[SEED] Kategori ditambahkan: Makanan & Minuman
[SEED] Produk ditambahkan: Laptop Gaming ROG (SKU: LAP-ROG-001)
[SEED] Produk ditambahkan: iPhone 15 Pro Max (SKU: IPH-15PM-256)
[SEED] Produk ditambahkan: Kemeja Batik Premium (SKU: BTIK-KMJ-01)
[SEED] Produk ditambahkan: Sepatu Sneakers Casual (SKU: SHOE-SNK-02)
[SEED] Produk ditambahkan: Kopi Arabica 250g (SKU: KOPI-ARB-250)

[SEED] Seeding selesai!
```

---

## Menjalankan Aplikasi

### Start Development Server

```bash
pserve development.ini
```

Server akan berjalan di **http://localhost:6543**

### Test API via Browser / curl

**1. Home Endpoint (API Info)**
```bash
curl http://localhost:6543/

# Response:
{
    "status": "ok",
    "service": "Category Product API",
    "version": "1.0.0",
    "author": "Farid Rizky Fauzan",
    "nim": "124140210",
    "kelas": "RA",
    "endpoints": {
        "categories": "/api/v1/categories",
        "products": "/api/v1/products"
    }
}
```

**2. Get All Categories**
```bash
curl http://localhost:6543/api/v1/categories
```

**3. Get All Products**
```bash
curl http://localhost:6543/api/v1/products
```

**4. Create New Category**
```bash
# Windows PowerShell
Invoke-RestMethod -Uri "http://localhost:6543/api/v1/categories" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"name": "Buku", "description": "Kategori buku dan majalah", "is_active": true}'

# macOS/Linux
curl -X POST http://localhost:6543/api/v1/categories \
  -H "Content-Type: application/json" \
  -d '{"name": "Buku", "description": "Kategori buku dan majalah", "is_active": true}'
```

**5. Create New Product**
```bash
# Windows PowerShell
Invoke-RestMethod -Uri "http://localhost:6543/api/v1/products" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"name": "Mouse Gaming", "price": 450000, "sku": "MSE-GMG-01", "stock": 20, "category_id": 1}'

# macOS/Linux
curl -X POST http://localhost:6543/api/v1/products \
  -H "Content-Type: application/json" \
  -d '{"name": "Mouse Gaming", "price": 450000, "sku": "MSE-GMG-01", "stock": 20, "category_id": 1}'
```

**6. Update Product**
```bash
# Windows PowerShell
Invoke-RestMethod -Uri "http://localhost:6543/api/v1/products/1" `
  -Method PUT `
  -ContentType "application/json" `
  -Body '{"price": 24999000, "stock": 10}'

# macOS/Linux
curl -X PUT http://localhost:6543/api/v1/products/1 \
  -H "Content-Type: application/json" \
  -d '{"price": 24999000, "stock": 10}'
```

**7. Delete Product (Soft Delete)**
```bash
# Windows PowerShell
Invoke-RestMethod -Uri "http://localhost:6543/api/v1/products/1" -Method DELETE

# macOS/Linux
curl -X DELETE http://localhost:6543/api/v1/products/1
```

---

## Menjalankan Unit Tests

### Run All Tests

```bash
pytest
```

### Run Specific Test File

```bash
pytest tests/test_product.py
pytest tests/test_category.py
pytest tests/test_api.py
```

### Run dengan Verbose Output

```bash
pytest -v
```

### Expected Output

```
=============================== test session starts ===============================
collected 11 items

tests/test_api.py::test_home_endpoint PASSED                                 [  9%]
tests/test_api.py::test_get_categories_empty PASSED                          [ 18%]
tests/test_api.py::test_create_category PASSED                               [ 27%]
tests/test_api.py::test_get_products_empty PASSED                            [ 36%]
tests/test_api.py::test_create_product PASSED                                [ 45%]
tests/test_api.py::test_create_product_duplicate_sku PASSED                  [ 54%]
tests/test_category.py::test_category_model PASSED                           [ 63%]
tests/test_category.py::test_category_service_create PASSED                  [ 72%]
tests/test_category.py::test_category_service_get_all PASSED                 [ 81%]
tests/test_category.py::test_category_service_soft_delete PASSED             [ 90%]
tests/test_product.py::test_product_model PASSED                             [100%]

=============================== 11 passed in 2.34s ================================
```

---

## API Endpoints

### Category Endpoints

| Method | Endpoint | Deskripsi | Request Body | Response |
|--------|----------|-----------|--------------|----------|
| `GET` | `/api/v1/categories` | Get semua kategori aktif | - | `200 OK` + array kategori |
| `POST` | `/api/v1/categories` | Buat kategori baru | `{name, description?, is_active?}` | `201 Created` + objek kategori |
| `GET` | `/api/v1/categories/{id}` | Get detail kategori | - | `200 OK` + objek kategori |
| `PUT` | `/api/v1/categories/{id}` | Update kategori | `{name?, description?, is_active?}` | `200 OK` + objek kategori |
| `DELETE` | `/api/v1/categories/{id}` | Soft delete kategori | - | `204 No Content` |
| `GET` | `/api/v1/categories/{id}/products` | Get semua produk dalam kategori | - | `200 OK` + array produk |

### Product Endpoints

| Method | Endpoint | Deskripsi | Request Body | Response |
|--------|----------|-----------|--------------|----------|
| `GET` | `/api/v1/products` | Get semua produk aktif | - | `200 OK` + array produk |
| `POST` | `/api/v1/products` | Buat produk baru | `{name, price, sku, category_id, description?, stock?, is_active?}` | `201 Created` + objek produk |
| `GET` | `/api/v1/products/{id}` | Get detail produk | - | `200 OK` + objek produk |
| `PUT` | `/api/v1/products/{id}` | Update produk | `{name?, price?, stock?, category_id?, is_active?}` | `200 OK` + objek produk |
| `DELETE` | `/api/v1/products/{id}` | Soft delete produk | - | `204 No Content` |

### Validasi & Error Responses

**400 Bad Request** - Validasi gagal:
```json
{
    "errors": {
        "name": ["Nama kategori wajib diisi"],
        "price": ["Must be greater than or equal to 0.01."]
    }
}
```

**404 Not Found** - Resource tidak ditemukan:
```json
{
    "error": "Produk tidak ditemukan"
}
```

---

## Arsitektur & Design Pattern

### 1. MVC Pattern (Modified untuk REST API)

- **Models** (`models/`): SQLAlchemy ORM - definisi tabel dan relasi
- **Views** (`views/`): Controllers - handle HTTP request/response
- **Schemas** (`schemas/`): Marshmallow - validasi data input/output
- **Services** (`services/`): Business Logic Layer - operasi CRUD

### 2. Service Layer Pattern

Semua logika bisnis berada di `services/` untuk:
- **Reusability**: Logic dapat dipakai ulang di berbagai views
- **Testability**: Service dapat ditest terpisah dari HTTP layer
- **Maintainability**: Perubahan logika tidak affect views

### 3. Soft Delete Pattern

Menggunakan flag `is_active` (Boolean) untuk soft delete:
- Data tidak dihapus permanen dari database
- Riwayat data tetap tersimpan untuk audit trail
- Query default filter `is_active == True`

### 4. Repository Pattern (via Service Layer)

Service methods abstraksi database operations:
```python
# Tanpa service (views langsung query):
products = request.dbsession.query(Product).filter(Product.is_active == True).all()

# Dengan service (views panggil service method):
products = ProductService.get_all_products(request.dbsession)
```

---

## Komponen Teknis

### 1. SQLAlchemy ORM

**BaseModel** - Kolom common untuk semua model:
```python
class BaseModel(Base):
    __abstract__ = True
    id = Column(Integer, primary_key=True, autoincrement=True)
    created_at = Column(DateTime, default=utc_now, nullable=False)
    updated_at = Column(DateTime, default=utc_now, onupdate=utc_now)
```

**Relasi One-to-Many**:
```python
# Di Category model
products = relationship('Product', back_populates='category', cascade='all, delete-orphan')

# Di Product model
category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)
category = relationship('Category', back_populates='products')
```

### 2. Alembic Migration

**Generate migration:**
```bash
alembic -c development.ini revision --autogenerate -m "Migration message"
```

**Apply migration:**
```bash
alembic -c development.ini upgrade head
```

**Rollback migration:**
```bash
alembic -c development.ini downgrade -1
```

### 3. Marshmallow Validation

**Field Types & Validators:**
```python
name = fields.String(required=True, validate=validate.Length(min=2, max=100))
price = fields.Float(required=True, validate=validate.Range(min=0.01))
sku = fields.String(required=True, validate=validate.Length(min=3, max=50))
```

**Read-only Fields:**
```python
id = fields.Integer(dump_only=True)  # Hanya untuk serialization
created_at = fields.DateTime(dump_only=True)
```

### 4. CORS Configuration

**Global CORS Headers** (di `__init__.py`):
```python
def add_cors_headers_response_callback(event):
    event.response.headers.update({
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Methods': 'POST, GET, DELETE, PUT, OPTIONS',
        'Access-Control-Allow-Headers': 'Origin, Content-Type, Accept, Authorization',
    })
```

**Preflight Handler** (`views/cors.py`):
```python
@view_config(route_name='cors', request_method='OPTIONS')
def cors_options_view(request):
    return {}  # Header sudah ditambahkan oleh callback
```

---

## Troubleshooting

### Error: `psycopg2.OperationalError: could not connect to server`

**Solusi:**
- Pastikan PostgreSQL service berjalan
- Cek kredensial di `.env` sudah benar
- Test koneksi: `psql -U postgres -h localhost -d pertemuan7_db`

### Error: `alembic.util.exc.CommandError: Target database is not up to date`

**Solusi:**
```bash
alembic -c development.ini upgrade head
```

### Error: `ImportError: cannot import name 'Product' from 'category_product_api.models'`

**Solusi:**
- Pastikan `models/__init__.py` sudah import `Product` dan `Category`
- Jalankan `pip install -e .` untuk update editable installation

### Error: `IntegrityError: duplicate key value violates unique constraint "uq_products_sku"`

**Solusi:**
- SKU harus unik, gunakan SKU berbeda saat membuat produk baru
- Atau hapus produk lama dengan SKU yang sama

### Pytest Error: `fixture 'dbsession' not found`

**Solusi:**
- Pastikan file `tests/conftest.py` ada
- Jalankan pytest dari root folder proyek (bukan dari folder `tests/`)

---

## Pemenuhan Requirements

| Requirement | Status | Implementasi |
|-------------|--------|--------------|
| ✅ 2 model berelasi | Done | `Category` (1) → `Product` (many) dengan `ForeignKey` dan `relationship()` |
| ✅ CRUD lengkap | Done | 10 endpoints (5 category + 5 product): Create, Read All, Read Detail, Update, Delete |
| ✅ Marshmallow validation | Done | 6 schemas: `CategorySchema`, `CategoryCreateSchema`, `CategoryUpdateSchema`, `ProductSchema`, `ProductCreateSchema`, `ProductUpdateSchema` |
| ✅ Service layer | Done | `CategoryService` dan `ProductService` dengan 6-7 methods masing-masing |
| ✅ Alembic migration | Done | `alembic/env.py`, migration script di `versions/`, seeding script |
| ✅ Unit tests (min. 2 endpoint) | Done | 11 tests: `test_category.py` (4 tests), `test_product.py` (5 tests), `test_api.py` (6 tests) |
| ✅ Dokumentasi | Done | README lengkap dengan ERD, instalasi, usage, troubleshooting |

---

## Teknologi yang Digunakan

| Komponen | Teknologi | Versi |
|----------|-----------|-------|
| Backend Framework | Pyramid | 2.0.2+ |
| ORM | SQLAlchemy | 2.0.31+ |
| Database | PostgreSQL | 15+ |
| Migration Tool | Alembic | 1.13.0+ |
| Validation | Marshmallow | 3.19.0+ |
| Testing | pytest | 7.4.0+ |
| WSGI Server | Waitress | 3.0.0+ |
| HTTP Client (test) | WebTest | 3.0.0+ |

---

## Tangkapan Layar (Screenshots)

Bukti eksekusi aplikasi REST API Category-Product:

### 1. Alembic Migration & Database Seeding

Menunjukkan proses migrasi database dengan Alembic (`alembic upgrade head`) dan seeding data awal 3 kategori + 5 produk menggunakan script `initialize_db.py`.

![Migration & Seeding](screenshots/01-migration-seeding.png)

### 2. GET API Endpoints Testing

Testing endpoint `GET /api/v1/categories` dan `GET /api/v1/products` menggunakan `curl`, menampilkan data kategori dan produk lengkap dengan nested relationship (produk menampilkan kategori, kategori bisa menampilkan products).

![GET Endpoints](screenshots/02-get-endpoints.png)

### 3. POST API & Unit Tests

Menunjukkan pembuatan produk baru via `POST /api/v1/products` dengan response `201 Created`, serta hasil eksekusi unit tests dengan **9 tests PASSED** (4 category tests + 5 product tests) menggunakan pytest.

![POST & Tests](screenshots/03-post-unittest.png)

---

## Referensi

- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Alembic Documentation](https://alembic.sqlalchemy.org/)
- [Pyramid Framework](https://docs.pylonsproject.org/projects/pyramid/)
- [Marshmallow Documentation](https://marshmallow.readthedocs.io/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Pytest Documentation](https://docs.pytest.org/)

---

## Lisensi & Kontak

**Praktikum Pemrograman Web 2026/2027**  
Teknik Informatika - Institut Teknologi Sumatera

**Developed by:**  
Farid Rizky Fauzan (124140210) - Kelas RA

**Repository:**  
https://github.com/zann06/pemrograman_web_itera_124140210
