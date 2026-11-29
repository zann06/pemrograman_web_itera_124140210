"""
Model Product
Nama: Farid Rizky Fauzan
NIM: 124140210
Kelas: RA
Deskripsi: Model produk dengan foreign key ke Category (relasi many-to-one)
"""
from sqlalchemy import Column, String, Float, Text, Boolean, Integer, ForeignKey
from sqlalchemy.orm import relationship
from .base import BaseModel


class Product(BaseModel):
    """Model untuk produk."""
    __tablename__ = 'products'

    name = Column(String(100), nullable=False, index=True)
    description = Column(Text, nullable=True)
    price = Column(Float, nullable=False)
    sku = Column(String(50), unique=True, nullable=False, index=True)
    stock = Column(Integer, default=0, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    
    # Foreign key ke categories
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)

    # Relasi many-to-one ke Category
    category = relationship('Category', back_populates='products')

    def __repr__(self):
        return f"<Product(id={self.id}, name='{self.name}', sku='{self.sku}')>"
