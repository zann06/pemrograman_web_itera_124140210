"""
Product Schema
Validasi data produk menggunakan Marshmallow
"""
from marshmallow import Schema, fields, validate


class ProductSchema(Schema):
    """Schema untuk serialisasi dan validasi data produk."""
    id = fields.Integer(dump_only=True)
    name = fields.String(
        required=True,
        validate=validate.Length(min=2, max=100),
        error_messages={'required': 'Nama produk wajib diisi'}
    )
    description = fields.String(
        validate=validate.Length(max=500),
        allow_none=True
    )
    price = fields.Float(
        required=True,
        validate=validate.Range(min=0.01),
        error_messages={'required': 'Harga produk wajib diisi'}
    )
    sku = fields.String(
        required=True,
        validate=validate.Length(min=3, max=50),
        error_messages={'required': 'SKU produk wajib diisi'}
    )
    stock = fields.Integer(
        validate=validate.Range(min=0),
        load_default=0
    )
    is_active = fields.Boolean(load_default=True)
    category_id = fields.Integer(
        required=True,
        error_messages={'required': 'Category ID wajib diisi'}
    )
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)
    
    # Nested field untuk menampilkan category info (hanya saat dump)
    category = fields.Nested(lambda: CategoryBasicSchema(), dump_only=True)


class ProductCreateSchema(Schema):
    """Schema untuk membuat produk baru."""
    name = fields.String(
        required=True,
        validate=validate.Length(min=2, max=100),
        error_messages={'required': 'Nama produk wajib diisi'}
    )
    description = fields.String(
        validate=validate.Length(max=500),
        allow_none=True
    )
    price = fields.Float(
        required=True,
        validate=validate.Range(min=0.01),
        error_messages={'required': 'Harga produk wajib diisi'}
    )
    sku = fields.String(
        required=True,
        validate=validate.Length(min=3, max=50),
        error_messages={'required': 'SKU produk wajib diisi'}
    )
    stock = fields.Integer(
        validate=validate.Range(min=0),
        load_default=0
    )
    is_active = fields.Boolean(load_default=True)
    category_id = fields.Integer(
        required=True,
        error_messages={'required': 'Category ID wajib diisi'}
    )


class ProductUpdateSchema(Schema):
    """Schema untuk update produk (semua field opsional, kecuali SKU tidak bisa diubah)."""
    name = fields.String(validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    price = fields.Float(validate=validate.Range(min=0.01))
    stock = fields.Integer(validate=validate.Range(min=0))
    is_active = fields.Boolean()
    category_id = fields.Integer()


# Schema sederhana untuk nested category di dalam product
class CategoryBasicSchema(Schema):
    """Schema sederhana kategori untuk nested di ProductSchema."""
    id = fields.Integer()
    name = fields.String()
    description = fields.String()
