"""Custom django admin configuration for customers models."""

from django.contrib import admin

from backend.customers.models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    """Admin interface for Customer model."""

    list_display = ("id", "lead_full_name")
    search_fields = ("lead__full_name",)

    def lead_full_name(self, obj: Customer):
        """Return customer-lead full_name."""
        return obj.lead.full_name

    lead_full_name.short_description = "Full name"
