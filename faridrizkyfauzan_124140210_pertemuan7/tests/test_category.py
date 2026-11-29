"""
Unit Tests untuk Category Model dan Service
Nama: Farid Rizky Fauzan
NIM: 124140210
Kelas: RA
"""
import pytest
from category_product_api.models.category import Category
from category_product_api.services.category import CategoryService


def test_category_model(dbsession):
    """Test pembuatan model Category."""
    category = Category(
        name='Test Category',
        description='Category untuk testing',
        is_active=True,
    )
    dbsession.add(category)
    dbsession.flush()

    assert category.id is not None
    assert category.created_at is not None
    assert category.updated_at is not None
    assert category.name == 'Test Category'
    assert category.is_active is True


def test_category_service_create(dbsession):
    """Test CategoryService.create_category()."""
    category_data = {
        'name': 'Elektronik',
        'description': 'Produk elektronik',
        'is_active': True,
    }
    
    category = CategoryService.create_category(dbsession, category_data)
    
    assert category.id is not None
    assert category.name == 'Elektronik'
    assert category.description == 'Produk elektronik'


def test_category_service_get_all(dbsession):
    """Test CategoryService.get_all_categories()."""
    # Buat 2 kategori
    CategoryService.create_category(dbsession, {'name': 'Cat1', 'is_active': True})
    CategoryService.create_category(dbsession, {'name': 'Cat2', 'is_active': True})
    
    categories = CategoryService.get_all_categories(dbsession)
    
    assert len(categories) == 2


def test_category_service_soft_delete(dbsession):
    """Test CategoryService.delete_category() - soft delete."""
    category = CategoryService.create_category(dbsession, {'name': 'ToDelete', 'is_active': True})
    
    # Soft delete
    CategoryService.delete_category(dbsession, category)
    
    # Cek is_active menjadi False
    assert category.is_active is False
    
    # Cek tidak muncul di get_all_categories (default hanya aktif)
    active_categories = CategoryService.get_all_categories(dbsession)
    assert len(active_categories) == 0
