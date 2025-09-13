"""File contains custom view for products app."""

from django.contrib import messages
from django.db.models.deletion import ProtectedError
from django.shortcuts import redirect
from django.urls import reverse, reverse_lazy
from django.utils.safestring import mark_safe
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from backend.products.mixins import BaseProductView


class ProductsListView(BaseProductView, ListView):
    """View to display a list of all products."""

    template_action = "list"
    context_object_name = "products"
    permission_required = "products.view_product"


class ProductDetailView(BaseProductView, DetailView):
    """View to display detailed information about a single product."""

    template_action = "detail"
    permission_required = "products.view_product"


class ProductUpdateView(BaseProductView, UpdateView):
    """View to update an existing product."""

    template_action = "edit"
    fields = "title", "description", "price"
    permission_required = "products.change_product"

    def get_success_url(self):
        """Determine the URL to redirect to after successful product update."""
        return reverse(
            "products:product_detail",
            kwargs={"pk": self.object.pk},
        )


class ProductCreateView(BaseProductView, CreateView):
    """View to create a new product."""

    template_action = "create"
    permission_required = "products.add_product"
    fields = "title", "description", "price"
    success_url = reverse_lazy("products:products_list")


class ProductDeleteView(BaseProductView, DeleteView):
    """View to delete an existing product."""

    template_action = "delete"
    permission_required = "products.delete_product"
    success_url = reverse_lazy("products:products_list")

    def post(self, request, *args, **kwargs):
        """Handle POST request for deleting a product."""
        self.object = self.get_object()
        try:
            return super().post(request, *args, **kwargs)
        except ProtectedError:
            contracts = self.object.contracts.all()
            contracts_list = ", ".join(
                [f"<strong>{c.title}</strong>" for c in contracts]
            )
            messages.error(
                request,
                message=mark_safe(
                    f"Cannot delete product <strong>{self.object.title}</strong> "
                    f"because there are contracts {contracts_list} referencing it."
                ),
            )
            return redirect(self.success_url)
