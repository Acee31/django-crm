"""Base views and permission handling for the leads app."""

from backend.leads.models import Lead
from backend.products.mixins import BaseForbidden


class BaseLeadsView(BaseForbidden):
    """Base class for all leads-related views."""

    model = Lead
    template_prefix = "leads/leads-"
    template_action = None

    def get_template_names(self):
        """Determine the template names for the view based on the template_action."""
        if self.template_action:
            return f"{self.template_prefix}{self.template_action}.html"
        return super().get_template_names()
