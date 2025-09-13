"""File contains custom view for customers app."""

from django.urls import reverse, reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from backend.customers.mixins import BaseCustomersView


class CustomersListView(BaseCustomersView, ListView):
    """View to display a list of all customers."""

    template_action = "list"
    context_object_name = "customers"
    permission_required = "customers.view_customer"


class CustomerDetailView(BaseCustomersView, DetailView):
    """View to display detailed information about a single customer."""

    template_action = "detail"
    permission_required = "customers.view_customer"


class CustomerUpdateView(BaseCustomersView, UpdateView):
    """View to update an existing customer."""

    template_action = "edit"
    fields = ("contract",)
    permission_required = "customers.change_customer"

    def get_success_url(self):
        """Determine the URL to redirect to after successful customer update."""
        return reverse(
            "customers:customers_detail",
            kwargs={"pk": self.object.pk},
        )


class CustomerCreateView(BaseCustomersView, CreateView):
    """View to create a new customer."""

    template_action = "create"
    permission_required = "customers.add_customer"
    fields = "lead", "contract"
    success_url = reverse_lazy("customers:customers_list")


class CustomerDeleteView(BaseCustomersView, DeleteView):
    """View to delete an existing customer."""

    template_action = "delete"
    permission_required = "customers.delete_customer"
    success_url = reverse_lazy("customers:customers_list")
