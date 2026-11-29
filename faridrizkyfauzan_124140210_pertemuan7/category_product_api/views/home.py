"""
Home View
Endpoint root untuk info API
"""
from pyramid.view import view_config


@view_config(route_name='home', renderer='json')
def home_view(request):
    """Endpoint root untuk info API."""
    return {
        'status': 'ok',
        'service': 'Category Product API',
        'version': '1.0.0',
        'author': 'Farid Rizky Fauzan',
        'nim': '124140210',
        'kelas': 'RA',
        'endpoints': {
            'categories': '/api/v1/categories',
            'products': '/api/v1/products',
        }
    }
