from django.contrib import admin
from .models import Account, Category, Transaction


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ['name', 'account_type', 'balance', 'currency', 'user', 'is_active']
    list_filter = ['account_type', 'is_active', 'currency']
    search_fields = ['name', 'description']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'category_type', 'color', 'user', 'is_active']
    list_filter = ['category_type', 'is_active']
    search_fields = ['name', 'description']


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['date', 'transaction_type', 'amount', 'category', 'account', 'user']
    list_filter = ['transaction_type', 'date', 'is_recurring']
    search_fields = ['description', 'notes']
    date_hierarchy = 'date'