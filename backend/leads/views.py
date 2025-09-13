"""File contains custom view for leads app."""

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

from backend.leads.mixins import BaseLeadsView


class LeadsListView(BaseLeadsView, ListView):
    """View to display a list of all leads."""

    template_action = "list"
    context_object_name = "leads"
    permission_required = "leads.view_lead"


class LeadDetailView(BaseLeadsView, DetailView):
    """View to display detailed information about a single lead."""

    template_action = "detail"
    permission_required = "leads.view_lead"


class LeadUpdateView(BaseLeadsView, UpdateView):
    """View to update an existing lead."""

    template_action = "edit"
    fields = "full_name", "phone", "email", "ads"
    permission_required = "leads.change_lead"

    def get_success_url(self):
        """Determine the URL to redirect to after successful lead update."""
        return reverse(
            "leads:leads_detail",
            kwargs={"pk": self.object.pk},
        )


class LeadCreateView(BaseLeadsView, CreateView):
    """View to create a new lead."""

    template_action = "create"
    permission_required = "leads.add_lead"
    fields = "full_name", "phone", "email", "ads"
    success_url = reverse_lazy("leads:leads_list")


class LeadDeleteView(BaseLeadsView, DeleteView):
    """View to delete an existing lead."""

    template_action = "delete"
    permission_required = "leads.delete_lead"
    success_url = reverse_lazy("leads:leads_list")

    def post(self, request, *args, **kwargs):
        """Handle POST request for deleting a lead."""
        self.object = self.get_object()
        try:
            return super().post(request, *args, **kwargs)
        except ProtectedError:
            messages.error(
                request,
                message=mark_safe(
                    f"Cannot delete lead <strong>{self.object.full_name}</strong> "
                    f"because there are customer <strong>{self.object.customer.pk}</strong> "
                    f"referencing it."
                ),
            )
            return redirect(self.success_url)
