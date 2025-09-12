"""File contains URL configuration for contracts app."""

from django.urls import path

from backend.contracts.views import (
    ContractCreateView,
    ContractDeleteView,
    ContractDetailView,
    ContractListView,
    ContractUpdateView,
)

app_name = "contracts"

urlpatterns = [
    path("", ContractListView.as_view(), name="contracts_list"),
    path("new/", ContractCreateView.as_view(), name="contracts_create"),
    path("<int:pk>/", ContractDetailView.as_view(), name="contracts_detail"),
    path("<int:pk>/edit/", ContractUpdateView.as_view(), name="contracts_update"),
    path("<int:pk>/delete/", ContractDeleteView.as_view(), name="contracts_delete"),
]
