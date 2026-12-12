from django.contrib import admin
from .models import *

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'name', 'type', 'color', 'is_active')
    list_filter = ('user', 'type', 'is_active')
    search_fields = ('user', 'name', 'type')


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ('user', 'name', 'currency', 'initial_balance', 'balance', 'is_archived')
    list_filter = ('user', 'is_archived')
    search_fields = ('user', 'name')


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('user', 'account', 'category', 'amount', 'date', 'note', 'created_at', 'updated_at')
    list_filter = ('user', 'account', 'category', 'date', 'created_at')
    search_fields = ('user', 'account', 'category')
    date_hierarchy = 'date'