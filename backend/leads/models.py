"""File contains Lead model."""

from django.db import models

from backend.ads.models import Advertisement


class Lead(models.Model):
    """Model representing a lead."""

    full_name = models.CharField(
        max_length=50,
        help_text="Full name of lead",
    )
    phone = models.CharField(
        max_length=18,
        help_text="Phone of lead.",
    )
    email = models.EmailField(
        help_text="Email of lead.",
    )
    ads = models.ForeignKey(
        Advertisement,
        related_name="leads",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    def __str__(self):
        return f"{self.pk} {self.full_name}"
