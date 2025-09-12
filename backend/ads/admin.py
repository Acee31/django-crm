"""Custom django admin configuration for ads models."""

from django.contrib import admin

from backend.ads.models import Advertisement


@admin.register(Advertisement)
class AdvertisementAdmin(admin.ModelAdmin):
    """Admin interface for Advertisement model."""

    list_display = ("id", "title", "budget")
    search_fields = ("title",)
