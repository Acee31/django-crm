"""Configuration for leads app (default django file)."""

from django.apps import AppConfig


class LeadsConfig(AppConfig):
    """App config for leads app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "backend.leads"
