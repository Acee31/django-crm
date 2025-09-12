"""Configuration for contracts app (default django file)."""

from django.apps import AppConfig


class ContractsConfig(AppConfig):
    """App config for contracts app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "backend.contracts"
