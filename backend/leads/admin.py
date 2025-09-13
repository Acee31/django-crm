"""Custom django admin configuration for leads models."""

from django.contrib import admin

from backend.leads.models import Lead


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    """Admin interface for Lead model."""

    list_display = ("id", "full_name", "ads")
    search_fields = ("full_name", "ads")
