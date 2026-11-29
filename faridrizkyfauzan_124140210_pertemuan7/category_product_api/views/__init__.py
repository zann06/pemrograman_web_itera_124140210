"""
Views Package
Registrasi semua views
"""
from .cors import cors_options_view
from .home import home_view
from .category import (
    get_categories,
    create_category,
    get_category,
    update_category,
    delete_category,
    get_category_products,
)
from .product import (
    get_products,
    create_product,
    get_product,
    update_product,
    delete_product,
)

__all__ = [
    'cors_options_view',
    'home_view',
    'get_categories',
    'create_category',
    'get_category',
    'update_category',
    'delete_category',
    'get_category_products',
    'get_products',
    'create_product',
    'get_product',
    'update_product',
    'delete_product',
]
