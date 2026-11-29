"""
Product Service
Logika bisnis untuk operasi produk
"""
from typing import List, Optional
from ..models.product import Product


class ProductService:
    """Service untuk operasi produk."""

    @staticmethod
    def get_all_products(dbsession, include_inactive: bool = False) -> List[Product]:
        """Get semua produk aktif (atau semua jika include_inactive=True)."""
        query = dbsession.query(Product)
        if not include_inactive:
            query = query.filter(Product.is_active == True)
        return query.all()

    @staticmethod
    def get_product_by_id(dbsession, product_id: int) -> Optional[Product]:
        """Get produk berdasarkan ID."""
        return dbsession.get(Product, product_id)

    @staticmethod
    def get_product_by_sku(dbsession, sku: str) -> Optional[Product]:
        """Get produk berdasarkan SKU."""
        return dbsession.query(Product).filter(Product.sku == sku).first()

    @staticmethod
    def create_product(dbsession, product_data: dict) -> Product:
        """Buat produk baru."""
        product = Product(**product_data)
        dbsession.add(product)
        dbsession.flush()
        return product

    @staticmethod
    def update_product(dbsession, product: Product, update_data: dict) -> Product:
        """Update produk existing."""
        for field, value in update_data.items():
            setattr(product, field, value)
        dbsession.add(product)
        dbsession.flush()
        return product

    @staticmethod
    def delete_product(dbsession, product: Product) -> None:
        """Soft delete produk."""
        product.is_active = False
        dbsession.add(product)
        dbsession.flush()

    @staticmethod
    def search_products(dbsession, keyword: str) -> List[Product]:
        """Cari produk berdasarkan nama atau SKU (case-insensitive)."""
        return dbsession.query(Product).filter(
            Product.is_active == True,
            (Product.name.ilike(f'%{keyword}%')) | (Product.sku.ilike(f'%{keyword}%'))
        ).all()
