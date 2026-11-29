"""
Unit Tests untuk Product Model dan Service
Nama: Farid Rizky Fauzan
NIM: 124140210
Kelas: RA
"""
import pytest
from category_product_api.models.category import Category
from category_product_api.models.product import Product
from category_product_api.services.category import CategoryService
from category_product_api.services.product import ProductService


def test_product_model(dbsession):
    """Test pembuatan model Product dengan relasi ke Category."""
    # Buat kategori dulu
    category = Category(name='Elektronik', is_active=True)
    dbsession.add(category)
    dbsession.flush()
    
    # Buat produk
    product = Product(
        name='Test Product',
        description='Deskripsi produk',
        price=99.99,
        sku='TEST-001',
        stock=10,
        is_active=True,
        category_id=category.id,
    )
    dbsession.add(product)
    dbsession.flush()

    assert product.id is not None
    assert product.created_at is not None
    assert product.updated_at is not None
    assert product.name == 'Test Product'
    assert product.sku == 'TEST-001'
    assert product.category_id == category.id
    assert product.category.name == 'Elektronik'


def test_product_service_create(dbsession):
    """Test ProductService.create_product()."""
    # Buat kategori
    category = CategoryService.create_category(dbsession, {'name': 'Fashion', 'is_active': True})
    
    product_data = {
        'name': 'Kemeja',
        'description': 'Kemeja casual',
        'price': 150000.00,
        'sku': 'KMJ-001',
        'stock': 25,
        'is_active': True,
        'category_id': category.id,
    }
    
    product = ProductService.create_product(dbsession, product_data)
    
    assert product.id is not None
    assert product.name == 'Kemeja'
    assert product.sku == 'KMJ-001'
    assert product.price == 150000.00


def test_product_service_get_by_sku(dbsession):
    """Test ProductService.get_product_by_sku()."""
    category = CategoryService.create_category(dbsession, {'name': 'Test', 'is_active': True})
    ProductService.create_product(dbsession, {
        'name': 'Product A',
        'price': 100.0,
        'sku': 'SKU-A',
        'category_id': category.id,
    })
    
    product = ProductService.get_product_by_sku(dbsession, 'SKU-A')
    
    assert product is not None
    assert product.name == 'Product A'


def test_product_service_soft_delete(dbsession):
    """Test ProductService.delete_product() - soft delete."""
    category = CategoryService.create_category(dbsession, {'name': 'Test', 'is_active': True})
    product = ProductService.create_product(dbsession, {
        'name': 'ToDelete',
        'price': 50.0,
        'sku': 'DEL-001',
        'category_id': category.id,
    })
    
    # Soft delete
    ProductService.delete_product(dbsession, product)
    
    # Cek is_active menjadi False
    assert product.is_active is False
    
    # Cek tidak muncul di get_all_products
    active_products = ProductService.get_all_products(dbsession)
    assert len(active_products) == 0


def test_category_product_relationship(dbsession):
    """Test relasi one-to-many antara Category dan Product."""
    # Buat kategori
    category = CategoryService.create_category(dbsession, {'name': 'Elektronik', 'is_active': True})
    
    # Buat 3 produk dalam kategori yang sama
    for i in range(3):
        ProductService.create_product(dbsession, {
            'name': f'Product {i}',
            'price': 100.0 * (i + 1),
            'sku': f'SKU-{i}',
            'category_id': category.id,
        })
    
    # Cek relasi
    dbsession.expire_all()  # Refresh untuk memuat relasi
    fresh_category = CategoryService.get_category_by_id(dbsession, category.id)
    
    assert len(fresh_category.products) == 3
    assert all(p.category_id == category.id for p in fresh_category.products)
