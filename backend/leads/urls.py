"""File contains URL configuration for leads app."""

from django.urls import path

from backend.leads.views import (
    LeadCreateView,
    LeadDeleteView,
    LeadDetailView,
    LeadsListView,
    LeadUpdateView,
)

app_name = "leads"

urlpatterns = [
    path("", LeadsListView.as_view(), name="leads_list"),
    path("new/", LeadCreateView.as_view(), name="leads_create"),
    path("<int:pk>/", LeadDetailView.as_view(), name="leads_detail"),
    path("<int:pk>/edit/", LeadUpdateView.as_view(), name="leads_update"),
    path("<int:pk>/delete/", LeadDeleteView.as_view(), name="leads_delete"),
]
