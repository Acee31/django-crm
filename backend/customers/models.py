"""File contains Customer model."""

from django.db import models

from backend.contracts.models import Contract
from backend.leads.models import Lead


class Customer(models.Model):
    """Model representing a customer."""

    lead = models.OneToOneField(
        Lead,
        on_delete=models.PROTECT,
        related_name="customer",
        help_text="The lead this customer was converted from",
    )
    contract = models.ForeignKey(
        Contract,
        on_delete=models.PROTECT,
        related_name="customers",
        help_text="Contract linked to the customer",
    )
