"""File contains Contract model."""

from django.core.exceptions import ValidationError
from django.db import models

from backend.products.models import Product


def contacts_directory_path(instance: "Contract", filename: str) -> str:
    """Return the path to upload the user's avatar image."""
    return f"contracts/contract_{instance.pk}/{filename}"


class Contract(models.Model):
    """Model representing an advertisement."""

    title = models.CharField(
        max_length=50,
        unique=True,
        help_text="Name of the contract",
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="contracts",
    )
    document = models.FileField(
        upload_to=contacts_directory_path,
        help_text="File containing the contract document",
        blank=True,
        null=True,
    )
    start_date = models.DateField(
        help_text="Date when the contract was signed",
    )
    end_date = models.DateField(
        help_text="Contract validity end date",
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Total amount specified in the contract",
    )

    def __str__(self):
        return f"Contract: {self.title} for {self.product.title}"

    def clean(self):
        """Ensure end_date is after start_date."""
        if self.end_date and self.start_date and self.end_date <= self.start_date:
            raise ValidationError("End date must be later than start date.")

    def save(self, *args, **kwargs):
        """First save without document if object has no PK yet."""
        if not self.pk and self.document:
            document = self.document
            self.document = None
            super().save(*args, **kwargs)
            self.document = document

        self.full_clean()
        super().save(*args, **kwargs)
