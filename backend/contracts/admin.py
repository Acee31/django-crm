"""Custom django admin configuration for contract models."""

from django.contrib import admin

from backend.contracts.models import Contract


@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    """Admin interface for Contract model."""

    list_display = ("id", "title", "start_date", "end_date")
    search_fields = ("title",)
