"""Custom django admin configuration for products models."""

from django.contrib import admin

from backend.products.models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Admin interface for Product model."""

    list_display = ("id", "title", "price")
    search_fields = ("title",)
