"""Base views and permission handling for the customers app."""

from backend.customers.models import Customer
from backend.products.mixins import BaseForbidden


class BaseCustomersView(BaseForbidden):
    """Base class for all customers-related views."""

    model = Customer
    template_prefix = "customers/customers-"
    template_action = None

    def get_template_names(self):
        """Determine the template names for the view based on the template_action."""
        if self.template_action:
            return f"{self.template_prefix}{self.template_action}.html"
        return super().get_template_names()
