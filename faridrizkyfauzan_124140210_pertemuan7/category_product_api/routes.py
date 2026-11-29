"""
Routes Configuration
Mendefinisikan semua endpoint API untuk Category dan Product
"""


def includeme(config):
    """Configure routes."""
    config.add_route('home', '/')
    
    # Category routes
    config.add_route('api_v1.categories', '/api/v1/categories')
    config.add_route('api_v1.category', r'/api/v1/categories/{id:\d+}')
    config.add_route('api_v1.category_products', r'/api/v1/categories/{id:\d+}/products')
    
    # Product routes
    config.add_route('api_v1.products', '/api/v1/products')
    config.add_route('api_v1.product', r'/api/v1/products/{id:\d+}')
