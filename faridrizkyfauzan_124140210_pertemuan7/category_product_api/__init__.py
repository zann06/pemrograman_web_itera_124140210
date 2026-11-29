"""
Category Product API - Entry Point
Nama: Farid Rizky Fauzan
NIM: 124140210
Kelas: RA
Deskripsi: REST API untuk manajemen kategori dan produk dengan relasi 1-to-many
"""
from pyramid.config import Configurator
from pyramid.events import NewResponse
from pyramid.renderers import JSON


def add_cors_headers_response_callback(event):
    """Menambahkan header CORS pada setiap HTTP response."""
    event.response.headers.update({
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Methods': 'POST, GET, DELETE, PUT, OPTIONS',
        'Access-Control-Allow-Headers': 'Origin, Content-Type, Accept, Authorization',
        'Access-Control-Max-Age': '1728000',
    })


def main(global_config, **settings):
    """This function returns a Pyramid WSGI application."""
    # Import helper untuk database URL
    from .models import get_database_url
    
    # Pertahankan SQLite in-memory saat pytest menjalankan testing
    if not str(settings.get('sqlalchemy.url', '')).startswith('sqlite:///:memory:'):
        settings['sqlalchemy.url'] = get_database_url()

    with Configurator(settings=settings) as config:
        # Konfigurasi JSON renderer dan CORS
        config.add_renderer('json', JSON(indent=4))
        config.add_subscriber(add_cors_headers_response_callback, NewResponse)
        config.add_route('cors', '/{path:.*}', request_method='OPTIONS')

        # Konfigurasi model dan routes
        config.include('.models')
        config.include('.routes')
        config.scan()

    return config.make_wsgi_app()
