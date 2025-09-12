"""File contains custom view for contracts app."""

from django.urls import reverse, reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from backend.contracts.mixins import BaseContractsView


class ContractListView(BaseContractsView, ListView):
    """View to display a list of all contracts."""

    template_action = "list"
    context_object_name = "contracts"
    permission_required = "contracts.view_contract"


class ContractDetailView(BaseContractsView, DetailView):
    """View to display detailed information about a single contract."""

    template_action = "detail"
    permission_required = "contracts.view_contract"


class ContractUpdateView(BaseContractsView, UpdateView):
    """View to update an existing contract."""

    template_action = "edit"
    fields = "title", "product", "amount", "start_date", "end_date", "document"
    permission_required = "contracts.change_contract"

    def get_success_url(self):
        """Determine the URL to redirect to after successful product update."""
        return reverse(
            "contracts:contracts_detail",
            kwargs={"pk": self.object.pk},
        )


class ContractCreateView(BaseContractsView, CreateView):
    """View to create a new contract."""

    template_action = "create"
    permission_required = "contracts.add_contract"
    fields = "title", "product", "amount", "document", "start_date", "end_date"
    success_url = reverse_lazy("contracts:contracts_list")


class ContractDeleteView(BaseContractsView, DeleteView):
    """View to delete an existing contract."""

    template_action = "delete"
    permission_required = "contracts.delete_contract"
    success_url = reverse_lazy("contracts:contracts_list")
