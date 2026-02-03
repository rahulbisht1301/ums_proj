from django.contrib import admin
from .models import Product, Cart, CartItem


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock', 'category', 'created_at')
    list_filter = ('category',)
    search_fields = ('name', 'description')


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0


class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'session_key', 'created_at', 'updated_at')
    inlines = [CartItemInline]


# Note: These models use 'shop_db' database
# You may need a custom admin site or database router for full admin support
# admin.site.register(Product, ProductAdmin)
# admin.site.register(Cart, CartAdmin)
