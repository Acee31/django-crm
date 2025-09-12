"""File contains custom view for products app."""

from django.urls import reverse, reverse_lazy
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
