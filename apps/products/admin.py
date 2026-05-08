from django.contrib import admin
from apps.products.models import ProductCategory, Product, ProductImage


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    fields = ['image', 'is_primary', 'order']


@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'parent', 'is_active', 'created_at']
    search_fields = ['name']
    list_filter = ['is_active']
    list_editable = ['is_active']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'stock', 'category', 'is_active', 'is_featured']
    search_fields = ['name', 'description']
    list_filter = ['is_active', 'is_featured', 'category']
    list_editable = ['is_active', 'is_featured', 'stock']
    inlines = [ProductImageInline]