"""
Category Views
Endpoint API untuk operasi kategori
Nama: Farid Rizky Fauzan
NIM: 124140210
Kelas: RA
"""
from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPBadRequest, HTTPNoContent

from ..services.category import CategoryService
from ..schemas.category import (
    CategorySchema,
    CategoryCreateSchema,
    CategoryUpdateSchema,
)
from ..schemas.product import ProductSchema


@view_config(route_name='api_v1.categories', request_method='GET', renderer='json')
def get_categories(request):
    """Get semua kategori aktif."""
    categories = CategoryService.get_all_categories(request.dbsession)
    schema = CategorySchema(many=True, exclude=['products'])
    return schema.dump(categories)


@view_config(route_name='api_v1.categories', request_method='POST', renderer='json')
def create_category(request):
    """Buat kategori baru."""
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})

    schema = CategoryCreateSchema()
    try:
        category_data = schema.load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    # Cek apakah nama kategori sudah ada
    if CategoryService.get_category_by_name(request.dbsession, category_data['name']):
        raise HTTPBadRequest(
            json={'errors': {'name': ['Kategori dengan nama ini sudah ada']}}
        )

    category = CategoryService.create_category(request.dbsession, category_data)
    request.response.status = 201
    return CategorySchema(exclude=['products']).dump(category)


@view_config(route_name='api_v1.category', request_method='GET', renderer='json')
def get_category(request):
    """Get kategori berdasarkan ID."""
    category_id = int(request.matchdict['id'])
    category = CategoryService.get_category_by_id(request.dbsession, category_id)
    if not category or not category.is_active:
        raise HTTPNotFound(json={'error': 'Kategori tidak ditemukan'})
    return CategorySchema(exclude=['products']).dump(category)


@view_config(route_name='api_v1.category', request_method='PUT', renderer='json')
def update_category(request):
    """Update kategori existing."""
    category_id = int(request.matchdict['id'])
    category = CategoryService.get_category_by_id(request.dbsession, category_id)
    if not category or not category.is_active:
        raise HTTPNotFound(json={'error': 'Kategori tidak ditemukan'})

    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})

    schema = CategoryUpdateSchema()
    try:
        update_data = schema.load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    # Cek duplikasi nama jika nama diubah
    if 'name' in update_data:
        existing = CategoryService.get_category_by_name(request.dbsession, update_data['name'])
        if existing and existing.id != category_id:
            raise HTTPBadRequest(
                json={'errors': {'name': ['Kategori dengan nama ini sudah ada']}}
            )

    updated_category = CategoryService.update_category(
        request.dbsession,
        category,
        update_data,
    )
    return CategorySchema(exclude=['products']).dump(updated_category)


@view_config(route_name='api_v1.category', request_method='DELETE')
def delete_category(request):
    """Soft delete kategori."""
    category_id = int(request.matchdict['id'])
    category = CategoryService.get_category_by_id(request.dbsession, category_id)
    if not category or not category.is_active:
        raise HTTPNotFound(json={'error': 'Kategori tidak ditemukan'})

    CategoryService.delete_category(request.dbsession, category)
    return HTTPNoContent()


@view_config(route_name='api_v1.category_products', request_method='GET', renderer='json')
def get_category_products(request):
    """Get semua produk dalam kategori tertentu."""
    category_id = int(request.matchdict['id'])
    products = CategoryService.get_category_products(request.dbsession, category_id)
    if products is None:
        raise HTTPNotFound(json={'error': 'Kategori tidak ditemukan'})
    
    schema = ProductSchema(many=True, exclude=['category'])
    return schema.dump(products)
