"""
Product Views
Endpoint API untuk operasi produk
Nama: Farid Rizky Fauzan
NIM: 124140210
Kelas: RA
"""
from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPBadRequest, HTTPNoContent

from ..services.product import ProductService
from ..services.category import CategoryService
from ..schemas.product import (
    ProductSchema,
    ProductCreateSchema,
    ProductUpdateSchema,
)


@view_config(route_name='api_v1.products', request_method='GET', renderer='json')
def get_products(request):
    """Get semua produk aktif."""
    products = ProductService.get_all_products(request.dbsession)
    schema = ProductSchema(many=True)
    return schema.dump(products)


@view_config(route_name='api_v1.products', request_method='POST', renderer='json')
def create_product(request):
    """Buat produk baru."""
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})

    schema = ProductCreateSchema()
    try:
        product_data = schema.load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    # Cek apakah SKU sudah ada
    if ProductService.get_product_by_sku(request.dbsession, product_data['sku']):
        raise HTTPBadRequest(
            json={'errors': {'sku': ['Produk dengan SKU ini sudah ada']}}
        )

    # Cek apakah category_id valid
    category = CategoryService.get_category_by_id(request.dbsession, product_data['category_id'])
    if not category or not category.is_active:
        raise HTTPBadRequest(
            json={'errors': {'category_id': ['Kategori tidak ditemukan atau tidak aktif']}}
        )

    product = ProductService.create_product(request.dbsession, product_data)
    request.response.status = 201
    return ProductSchema().dump(product)


@view_config(route_name='api_v1.product', request_method='GET', renderer='json')
def get_product(request):
    """Get produk berdasarkan ID."""
    product_id = int(request.matchdict['id'])
    product = ProductService.get_product_by_id(request.dbsession, product_id)
    if not product or not product.is_active:
        raise HTTPNotFound(json={'error': 'Produk tidak ditemukan'})
    return ProductSchema().dump(product)


@view_config(route_name='api_v1.product', request_method='PUT', renderer='json')
def update_product(request):
    """Update produk existing."""
    product_id = int(request.matchdict['id'])
    product = ProductService.get_product_by_id(request.dbsession, product_id)
    if not product or not product.is_active:
        raise HTTPNotFound(json={'error': 'Produk tidak ditemukan'})

    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})

    schema = ProductUpdateSchema()
    try:
        update_data = schema.load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    # Jika category_id diubah, validasi kategori baru
    if 'category_id' in update_data:
        category = CategoryService.get_category_by_id(request.dbsession, update_data['category_id'])
        if not category or not category.is_active:
            raise HTTPBadRequest(
                json={'errors': {'category_id': ['Kategori tidak ditemukan atau tidak aktif']}}
            )

    updated_product = ProductService.update_product(
        request.dbsession,
        product,
        update_data,
    )
    return ProductSchema().dump(updated_product)


@view_config(route_name='api_v1.product', request_method='DELETE')
def delete_product(request):
    """Soft delete produk."""
    product_id = int(request.matchdict['id'])
    product = ProductService.get_product_by_id(request.dbsession, product_id)
    if not product or not product.is_active:
        raise HTTPNotFound(json={'error': 'Produk tidak ditemukan'})

    ProductService.delete_product(request.dbsession, product)
    return HTTPNoContent()
