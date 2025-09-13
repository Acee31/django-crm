"""Base views and permission handling for the products app."""

from django.contrib.auth.mixins import PermissionRequiredMixin
from django.http import HttpResponseForbidden

from backend.products.models import Product


class BaseForbidden(PermissionRequiredMixin):
    """Permission mixin."""

    def has_permission(self):
        """Check login."""
        if not self.request.user.is_authenticated:
            return False
        return super().has_permission()

    def handle_no_permission(self):
        """Return human-readable response."""
        return HttpResponseForbidden("You don't have enough permissions.")


class BaseProductView(BaseForbidden):
    """Base class for all product-related views."""

    model = Product
    template_prefix = "products/products-"
    template_action = None

    def get_template_names(self):
        """Determine the template names for the view based on the template_action."""
        if self.template_action:
            return f"{self.template_prefix}{self.template_action}.html"
        return super().get_template_names()
