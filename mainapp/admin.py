from django.contrib import admin
from .models import ComputerSale


@admin.register(ComputerSale)
class ComputerSaleAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'customer_name', 'pc_model', 'price', 'payment_method', 'sold_at')
    list_filter = ('payment_method', 'is_corporate_client', 'sold_at')
    search_fields = ('order_number', 'customer_name', 'pc_model', 'cpu_model')
