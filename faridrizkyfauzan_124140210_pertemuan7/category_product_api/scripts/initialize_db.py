"""
Database Seeding Script
Nama: Farid Rizky Fauzan
NIM: 124140210
Kelas: RA
Deskripsi: Mengisi database dengan data awal kategori dan produk
"""
import transaction
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from ..models import get_database_url, get_session_factory, get_tm_session
from ..models.category import Category
from ..models.product import Product


def main():
    """Seed database dengan data awal."""
    config_uri = 'development.ini'
    setup_logging(config_uri)
    settings = get_appsettings(config_uri)
    settings['sqlalchemy.url'] = get_database_url()

    engine = engine_from_config(settings, 'sqlalchemy.')
    session_factory = get_session_factory(engine)

    with transaction.manager:
        dbsession = get_tm_session(session_factory, transaction.manager)
        
        # Seed Categories
        seed_categories = [
            Category(
                name='Elektronik',
                description='Produk elektronik dan gadget',
                is_active=True,
            ),
            Category(
                name='Fashion',
                description='Pakaian dan aksesoris',
                is_active=True,
            ),
            Category(
                name='Makanan & Minuman',
                description='Produk makanan dan minuman',
                is_active=True,
            ),
        ]
        
        for cat in seed_categories:
            if not dbsession.query(Category).filter_by(name=cat.name).first():
                dbsession.add(cat)
                print(f"[SEED] Kategori ditambahkan: {cat.name}")
        
        dbsession.flush()
        
        # Get category IDs
        elektronik = dbsession.query(Category).filter_by(name='Elektronik').first()
        fashion = dbsession.query(Category).filter_by(name='Fashion').first()
        makanan = dbsession.query(Category).filter_by(name='Makanan & Minuman').first()
        
        # Seed Products
        seed_products = [
            Product(
                name='Laptop Gaming ROG',
                description='Laptop gaming high-end dengan RTX 4090',
                price=25999000.00,
                sku='LAP-ROG-001',
                stock=15,
                is_active=True,
                category_id=elektronik.id,
            ),
            Product(
                name='iPhone 15 Pro Max',
                description='Smartphone Apple terbaru 256GB',
                price=19999000.00,
                sku='IPH-15PM-256',
                stock=30,
                is_active=True,
                category_id=elektronik.id,
            ),
            Product(
                name='Kemeja Batik Premium',
                description='Kemeja batik motif modern slim fit',
                price=350000.00,
                sku='BTIK-KMJ-01',
                stock=50,
                is_active=True,
                category_id=fashion.id,
            ),
            Product(
                name='Sepatu Sneakers Casual',
                description='Sepatu sneakers nyaman untuk aktivitas harian',
                price=750000.00,
                sku='SHOE-SNK-02',
                stock=40,
                is_active=True,
                category_id=fashion.id,
            ),
            Product(
                name='Kopi Arabica 250g',
                description='Kopi arabica premium single origin',
                price=85000.00,
                sku='KOPI-ARB-250',
                stock=100,
                is_active=True,
                category_id=makanan.id,
            ),
        ]
        
        for prod in seed_products:
            if not dbsession.query(Product).filter_by(sku=prod.sku).first():
                dbsession.add(prod)
                print(f"[SEED] Produk ditambahkan: {prod.name} (SKU: {prod.sku})")
        
        print("\n[SEED] Seeding selesai!")


if __name__ == '__main__':
    main()
