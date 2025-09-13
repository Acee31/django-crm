"""File contains Advertisement model."""

from django.db import models

from backend.products.models import Product


class Advertisement(models.Model):
    """Model representing an advertisement."""

    class PromotionChannel(models.TextChoices):
        """Choices for promotion_channel."""

        SOCIAL_MEDIA = "social_media", "Social Media"
        EMAIL = "email", "Email"
        SEARCH_ENGINE = "search_engine", "Search Engine"
        AFFILIATE = "affiliate", "Affiliate"
        OFFLINE = "offline", "Offline"

    title = models.CharField(
        max_length=50,
        unique=True,
        help_text="Name of advertisement",
    )
    promotion_channel = models.CharField(
        max_length=50,
        choices=PromotionChannel.choices,
        default=PromotionChannel.SOCIAL_MEDIA,
        help_text="Select the channel through which this advertisement will be promoted.",
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="advertisement",
    )
    budget = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Budget allocated for this advertising campaign",
    )

    def __str__(self):
        return f"pk={self.pk}, title={self.title}, product={self.product.title}"

    @property
    def leads_count(self):
        """Return the number of leads for this advertisement."""
        return self.leads.count()

    @property
    def customers_count(self):
        """Return the number of customers converted from this advertisement's leads."""
        return sum(1 for lead in self.leads.all() if hasattr(lead, "customer"))

    @property
    def profit(self):
        """Return the ratio of total contract amounts to ad budget.

        If no contracts exist, return None.
        """
        total_contract_amount = sum(
            lead.customer.contract.amount
            for lead in self.leads.all()
            if hasattr(lead, "customer")
        )
        if self.budget == 0:
            return None
        return total_contract_amount / self.budget
