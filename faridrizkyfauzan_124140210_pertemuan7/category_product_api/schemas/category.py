"""
Category Schema
Validasi data kategori menggunakan Marshmallow
"""
from marshmallow import Schema, fields, validate


class CategorySchema(Schema):
    """Schema untuk serialisasi dan validasi data kategori."""
    id = fields.Integer(dump_only=True)
    name = fields.String(
        required=True,
        validate=validate.Length(min=2, max=100),
        error_messages={'required': 'Nama kategori wajib diisi'}
    )
    description = fields.String(
        validate=validate.Length(max=500),
        allow_none=True
    )
    is_active = fields.Boolean()
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)
    
    # Nested field untuk menampilkan products (opsional, hanya saat dump)
    products = fields.List(fields.Nested(lambda: ProductBasicSchema()), dump_only=True)


class CategoryCreateSchema(Schema):
    """Schema untuk membuat kategori baru (tanpa field read-only)."""
    name = fields.String(
        required=True,
        validate=validate.Length(min=2, max=100),
        error_messages={'required': 'Nama kategori wajib diisi'}
    )
    description = fields.String(
        validate=validate.Length(max=500),
        allow_none=True
    )
    is_active = fields.Boolean(load_default=True)


class CategoryUpdateSchema(Schema):
    """Schema untuk update kategori (semua field opsional)."""
    name = fields.String(validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    is_active = fields.Boolean()


# Schema sederhana untuk nested product di dalam category
class ProductBasicSchema(Schema):
    """Schema sederhana produk untuk nested di CategorySchema."""
    id = fields.Integer()
    name = fields.String()
    sku = fields.String()
    price = fields.Float()
    stock = fields.Integer()
