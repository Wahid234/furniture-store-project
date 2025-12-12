from django.contrib import admin
from .models import Category, Product, ProductImage, Customer, ShippingAddress, Order, OrderItem, Review, Wishlist

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1

class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'quantity', 'is_active']
    list_filter = ['category', 'is_active']
    inlines = [ProductImageInline]
    search_fields = ['name']

class ShippingAddressInline(admin.TabularInline):
    model = ShippingAddress
    extra = 1

class CustomerAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone']
    inlines = [ShippingAddressInline]

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    autocomplete_fields = ['product']

class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'status', 'total_price', 'created_at']
    list_filter = ['status']
    inlines = [OrderItemInline]
    readonly_fields = ['created_at']

admin.site.register(Category)
admin.site.register(Product, ProductAdmin)
admin.site.register(Customer, CustomerAdmin)
admin.site.register(Order, OrderAdmin)
admin.site.register(Review)
admin.site.register(Wishlist)


