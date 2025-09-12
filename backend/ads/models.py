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
