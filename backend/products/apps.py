"""Configuration for products app (default django file)."""

from django.apps import AppConfig


class ProductsConfig(AppConfig):
    """App config for products app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "backend.products"
