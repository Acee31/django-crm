"""Configuration for customers app (default django file)."""

from django.apps import AppConfig


class CustomersConfig(AppConfig):
    """App config for customers app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "backend.customers"
