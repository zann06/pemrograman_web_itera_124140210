# ==============================================================================
# Berkas    : views/matakuliah.py
# Topik     : CRUD Views REST API Matakuliah (Tugas Pertemuan 6)
# Nama      : Farid Rizky Fauzan
# NIM       : 124140210
# Kelas     : RA
# ==============================================================================
from pyramid.view import view_config
from pyramid.httpexceptions import (
    HTTPNotFound,
    HTTPBadRequest,
)

from ..models import Matakuliah

# Batas nilai yang dianggap wajar untuk kolom integer matakuliah
NILAI_MINIMUM = 1          # sks & semester tidak boleh nol atau negatif
SKS_MAKSIMUM = 6           # SKS maksimum satu mata kuliah
SEMESTER_MAKSIMUM = 14     # semester maksimum


def _parse_int(nilai, nama_field, maksimum):
    """Mengubah input menjadi int dan memvalidasi rentangnya.

    Mengembalikan tuple (nilai_int, pesan_error). Jika validasi gagal,
    nilai_int adalah None dan pesan_error berisi keterangan untuk client.
    """
    try:
        angka = int(nilai)
    except (TypeError, ValueError):
        return None, f'Field {nama_field} harus berupa bilangan bulat!'

    if angka < NILAI_MINIMUM:
        return None, f'Field {nama_field} tidak boleh nol atau negatif!'
    if angka > maksimum:
        return None, f'Field {nama_field} maksimal {maksimum}!'
    return angka, None


@view_config(route_name='matakuliah_list', renderer='json')
def matakuliah_list(request):
    """View untuk mengambil seluruh daftar mata kuliah (READ ALL)."""
    dbsession = request.dbsession
    matakuliahs = (
        dbsession.query(Matakuliah).order_by(Matakuliah.id.asc()).all()
    )
    return {'matakuliahs': [m.to_dict() for m in matakuliahs]}


@view_config(route_name='matakuliah_detail', renderer='json')
def matakuliah_detail(request):
    """Ambil detail satu mata kuliah berdasarkan ID (READ ONE)."""
    dbsession = request.dbsession
    matakuliah_id = request.matchdict['id']
    matakuliah = (
        dbsession.query(Matakuliah).filter_by(id=matakuliah_id).first()
    )

    if matakuliah is None:
        return HTTPNotFound(json_body={
            'error': f'Matakuliah dengan ID {matakuliah_id} tidak ditemukan'
        })

    return {'matakuliah': matakuliah.to_dict()}


@view_config(
    route_name='matakuliah_add', request_method='POST', renderer='json'
)
def matakuliah_add(request):
    """View untuk menambahkan mata kuliah baru dari payload JSON (CREATE)."""
    try:
        json_data = request.json_body
    except (ValueError, TypeError):
        return HTTPBadRequest(json_body={
            'error': 'Payload request harus berupa JSON yang valid!'
        })

    # Validasi field wajib
    for field in ['kode_mk', 'nama_mk', 'sks', 'semester']:
        if field not in json_data or json_data[field] in ('', None):
            return HTTPBadRequest(json_body={
                'error': f'Field {field} wajib diisi!'
            })

    # Validasi sks & semester agar berupa integer positif
    sks, error = _parse_int(json_data['sks'], 'sks', SKS_MAKSIMUM)
    if error:
        return HTTPBadRequest(json_body={'error': error})

    semester, error = _parse_int(
        json_data['semester'], 'semester', SEMESTER_MAKSIMUM
    )
    if error:
        return HTTPBadRequest(json_body={'error': error})

    dbsession = request.dbsession

    # kode_mk bersifat unik -> cegah duplikat dengan pesan yang jelas
    duplikat = (
        dbsession.query(Matakuliah)
        .filter_by(kode_mk=json_data['kode_mk'])
        .first()
    )
    if duplikat is not None:
        return HTTPBadRequest(json_body={
            'error': (
                f"Kode mata kuliah {json_data['kode_mk']} "
                'sudah terdaftar!'
            )
        })

    matakuliah = Matakuliah(
        kode_mk=json_data['kode_mk'],
        nama_mk=json_data['nama_mk'],
        sks=sks,
        semester=semester,
    )
    dbsession.add(matakuliah)
    # Flush agar nilai primary key hasil autoincrement langsung terisi
    dbsession.flush()

    return {'success': True, 'matakuliah': matakuliah.to_dict()}


@view_config(
    route_name='matakuliah_update', request_method='PUT', renderer='json'
)
def matakuliah_update(request):
    """View untuk memperbarui data mata kuliah berdasarkan ID (UPDATE)."""
    dbsession = request.dbsession
    matakuliah_id = request.matchdict['id']

    matakuliah = (
        dbsession.query(Matakuliah).filter_by(id=matakuliah_id).first()
    )
    if matakuliah is None:
        return HTTPNotFound(json_body={
            'error': f'Matakuliah dengan ID {matakuliah_id} tidak ditemukan'
        })

    try:
        json_data = request.json_body
    except (ValueError, TypeError):
        return HTTPBadRequest(json_body={
            'error': 'Payload request harus berupa JSON yang valid!'
        })

    if 'kode_mk' in json_data:
        # Pastikan kode baru tidak dipakai matakuliah lain
        duplikat = (
            dbsession.query(Matakuliah)
            .filter(
                Matakuliah.kode_mk == json_data['kode_mk'],
                Matakuliah.id != matakuliah.id,
            )
            .first()
        )
        if duplikat is not None:
            return HTTPBadRequest(json_body={
                'error': (
                    f"Kode mata kuliah {json_data['kode_mk']} "
                    'sudah terdaftar!'
                )
            })
        matakuliah.kode_mk = json_data['kode_mk']

    if 'nama_mk' in json_data:
        if not json_data['nama_mk']:
            return HTTPBadRequest(json_body={
                'error': 'Field nama_mk tidak boleh kosong!'
            })
        matakuliah.nama_mk = json_data['nama_mk']

    if 'sks' in json_data:
        sks, error = _parse_int(json_data['sks'], 'sks', SKS_MAKSIMUM)
        if error:
            return HTTPBadRequest(json_body={'error': error})
        matakuliah.sks = sks

    if 'semester' in json_data:
        semester, error = _parse_int(
            json_data['semester'], 'semester', SEMESTER_MAKSIMUM
        )
        if error:
            return HTTPBadRequest(json_body={'error': error})
        matakuliah.semester = semester

    return {'success': True, 'matakuliah': matakuliah.to_dict()}


@view_config(
    route_name='matakuliah_delete', request_method='DELETE', renderer='json'
)
def matakuliah_delete(request):
    """View untuk menghapus mata kuliah berdasarkan ID (DELETE)."""
    dbsession = request.dbsession
    matakuliah_id = request.matchdict['id']

    matakuliah = (
        dbsession.query(Matakuliah).filter_by(id=matakuliah_id).first()
    )
    if matakuliah is None:
        return HTTPNotFound(json_body={
            'error': f'Matakuliah dengan ID {matakuliah_id} tidak ditemukan'
        })

    dbsession.delete(matakuliah)

    return {
        'success': True,
        'message': f'Matakuliah dengan ID {matakuliah_id} berhasil dihapus',
    }
