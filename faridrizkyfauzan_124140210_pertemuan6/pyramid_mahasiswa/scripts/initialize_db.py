# ==============================================================================
# Berkas    : scripts/initialize_db.py
# Topik     : Seeding data awal (Mahasiswa & Matakuliah)
# Nama      : Farid Rizky Fauzan
# NIM       : 124140210
# Kelas     : RA
# ==============================================================================
import argparse
import sys
from datetime import date

from pyramid.paster import bootstrap, setup_logging
from sqlalchemy.exc import OperationalError

from .. import models


def setup_models(dbsession):
    """Menambahkan data awal (seeding) mahasiswa dan matakuliah."""
    # -------------------- Seeding Mahasiswa --------------------
    mahasiswa1 = models.Mahasiswa(
        nim='12345',
        nama='Budi Santoso',
        jurusan='Teknik Informatika',
        tanggal_lahir=date(2000, 5, 15),
        alamat='Jl. Merdeka No. 123, Bandung',
    )

    mahasiswa2 = models.Mahasiswa(
        nim='54321',
        nama='Siti Aminah',
        jurusan='Sistem Informasi',
        tanggal_lahir=date(2001, 8, 22),
        alamat='Jl. Mawar No. 45, Jakarta',
    )

    dbsession.add(mahasiswa1)
    dbsession.add(mahasiswa2)

    # -------------------- Seeding Matakuliah --------------------
    # Minimal 3 data mata kuliah sesuai spesifikasi tugas
    daftar_matakuliah = [
        models.Matakuliah(
            kode_mk='IF2110',
            nama_mk='Pemrograman Web',
            sks=3,
            semester=3,
        ),
        models.Matakuliah(
            kode_mk='IF3140',
            nama_mk='Basis Data',
            sks=4,
            semester=5,
        ),
        models.Matakuliah(
            kode_mk='IF2220',
            nama_mk='Struktur Data',
            sks=3,
            semester=4,
        ),
        models.Matakuliah(
            kode_mk='IF4010',
            nama_mk='Kecerdasan Buatan',
            sks=3,
            semester=7,
        ),
    ]

    for matakuliah in daftar_matakuliah:
        dbsession.add(matakuliah)


def parse_args(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'config_uri',
        help='Configuration file, e.g., development.ini',
    )
    return parser.parse_args(argv[1:])


def main(argv=sys.argv):
    args = parse_args(argv)
    setup_logging(args.config_uri)
    env = bootstrap(args.config_uri)

    try:
        with env['request'].tm:
            dbsession = env['request'].dbsession
            setup_models(dbsession)
            print('Berhasil memasukkan data seeding awal '
                  'mahasiswa & matakuliah!')
    except OperationalError:
        print('''
Pyramid gagal terhubung ke database SQL.

Pastikan service PostgreSQL berjalan dan connection string
 pada development.ini sudah benar.
            ''')


if __name__ == '__main__':
    main()
