"""
Category Service
Logika bisnis untuk operasi kategori
"""
from typing import List, Optional
from ..models.category import Category


class CategoryService:
    """Service untuk operasi kategori."""

    @staticmethod
    def get_all_categories(dbsession, include_inactive: bool = False) -> List[Category]:
        """Get semua kategori aktif (atau semua jika include_inactive=True)."""
        query = dbsession.query(Category)
        if not include_inactive:
            query = query.filter(Category.is_active == True)
        return query.all()

    @staticmethod
    def get_category_by_id(dbsession, category_id: int) -> Optional[Category]:
        """Get kategori berdasarkan ID."""
        return dbsession.get(Category, category_id)

    @staticmethod
    def get_category_by_name(dbsession, name: str) -> Optional[Category]:
        """Get kategori berdasarkan nama (case-insensitive)."""
        return dbsession.query(Category).filter(
            Category.name.ilike(name)
        ).first()

    @staticmethod
    def create_category(dbsession, category_data: dict) -> Category:
        """Buat kategori baru."""
        category = Category(**category_data)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def update_category(dbsession, category: Category, update_data: dict) -> Category:
        """Update kategori existing."""
        for field, value in update_data.items():
            setattr(category, field, value)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def delete_category(dbsession, category: Category) -> None:
        """Soft delete kategori."""
        category.is_active = False
        dbsession.add(category)
        dbsession.flush()

    @staticmethod
    def get_category_products(dbsession, category_id: int):
        """Get semua produk aktif dalam kategori tertentu."""
        category = dbsession.get(Category, category_id)
        if not category:
            return None
        # Filter hanya produk aktif
        return [p for p in category.products if p.is_active]
