"""File contains Product model."""

from django.db import models


class Product(models.Model):
    """Model representing a product."""

    title = models.CharField(
        max_length=50,
        help_text="Name of product",
        unique=True,
    )
    description = models.TextField(
        max_length=200,
        help_text="Description of product",
        blank=True,
        null=True,
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Price of product",
    )

    def __str__(self):
        return f"pk={self.pk}, title={self.title} {self.price}"
