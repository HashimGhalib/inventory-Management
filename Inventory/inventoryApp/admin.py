from django.contrib import admin
from .models import InventoryItem, Category, Profile, Products, Sale, SoldOutItems


class InventoryItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'quantity', 'price', 'category', 'date_created', 'user']
    readonly_fields = ['price']


class ProfileAdmin(admin.ModelAdmin):
    list_display = ['id', 'email', 'first_name', 'last_name', 'age', 'phone_number', 'city', 'active']


class SaleAdmin(admin.ModelAdmin):
    list_display = ['item', 'unit_sold', 'buyer', 'sales_amount', 'sales_date', 'sales_number']


class SoldOutItemAdmin(admin.ModelAdmin):
    list_display = ['item', 'quantity_sold', 'date_sold']


admin.site.register(InventoryItem, InventoryItemAdmin)
admin.site.register(Category)
admin.site.register(Products)
admin.site.register(Profile, ProfileAdmin)
admin.site.register(Sale, SaleAdmin)
admin.site.register(SoldOutItems, SoldOutItemAdmin)

# Register your models here.
