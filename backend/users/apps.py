"""Configuration for users app (default django file)."""

from django.apps import AppConfig


class RegistrationConfig(AppConfig):
    """App config for users app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "backend.users"
