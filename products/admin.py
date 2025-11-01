from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'product_url', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'description']
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'description', 'price')
        }),
        ('Медиа и ссылки', {
            'fields': ('image', 'product_url')
        }),
    )