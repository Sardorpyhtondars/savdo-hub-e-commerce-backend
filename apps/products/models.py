from django.core.validators import MinValueValidator
from django.db import models
from apps.shared.models import BaseModel


class ProductCategory(BaseModel):
    name = models.CharField(max_length=255)
    icon = models.CharField(max_length=255, blank=True, help_text="Lucide icon name e.g. 'baby'")
    parent = models.ForeignKey(
        'self', on_delete=models.PROTECT,
        related_name='children', null=True, blank=True
    )
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'product_categories'
        verbose_name = 'Product Category'
        verbose_name_plural = 'Product Categories'


class Product(BaseModel):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='products/', null=True, blank=True)
    price = models.DecimalField(
        max_digits=15, decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    stock = models.PositiveIntegerField(default=0)
    category = models.ForeignKey(
        ProductCategory, on_delete=models.PROTECT,
        related_name='products', null=True, blank=True
    )
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'products'
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
        ordering = ['-created_at']


class ProductImage(BaseModel):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name='images'
    )
    image = models.ImageField(upload_to='products/')
    is_primary = models.BooleanField(default=False)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        db_table = 'product_images'
        ordering = ['order']