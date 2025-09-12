"""Base views and permission handling for the ads app."""

from backend.ads.models import Advertisement
from backend.products.mixins import BaseForbidden


class BaseAdsView(BaseForbidden):
    """Base class for all ads-related views."""

    model = Advertisement
    template_prefix = "ads/ads-"
    template_action = None

    def get_template_names(self):
        """Determine the template names for the view based on the template_action."""
        if self.template_action:
            return f"{self.template_prefix}{self.template_action}.html"
        return super().get_template_names()
