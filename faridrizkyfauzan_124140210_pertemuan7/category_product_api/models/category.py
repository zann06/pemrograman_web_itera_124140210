"""
Model Category
Nama: Farid Rizky Fauzan
NIM: 124140210
Kelas: RA
Deskripsi: Model kategori produk dengan relasi one-to-many ke Product
"""
from sqlalchemy import Column, String, Text, Boolean
from sqlalchemy.orm import relationship
from .base import BaseModel


class Category(BaseModel):
    """Model untuk kategori produk."""
    __tablename__ = 'categories'

    name = Column(String(100), nullable=False, unique=True, index=True)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    # Relasi one-to-many ke Product
    products = relationship(
        'Product',
        back_populates='category',
        cascade='all, delete-orphan',
        lazy='select'
    )

    def __repr__(self):
        return f"<Category(id={self.id}, name='{self.name}')>"
