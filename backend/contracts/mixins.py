"""Base views and permission handling for the contracts app."""

from backend.contracts.models import Contract
from backend.products.mixins import BaseForbidden


class BaseContractsView(BaseForbidden):
    """Base class for all contracts-related views."""

    model = Contract
    template_prefix = "contracts/contracts-"
    template_action = None

    def get_template_names(self):
        """Determine the template names for the view based on the template_action."""
        if self.template_action:
            return f"{self.template_prefix}{self.template_action}.html"
        return super().get_template_names()
