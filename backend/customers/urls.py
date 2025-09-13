"""File contains URL configuration for customers app."""

from django.urls import path

from backend.customers.views import (
    CustomerCreateView,
    CustomerDeleteView,
    CustomerDetailView,
    CustomersListView,
    CustomerUpdateView,
)

app_name = "customers"

urlpatterns = [
    path("", CustomersListView.as_view(), name="customers_list"),
    path("new/", CustomerCreateView.as_view(), name="customers_create"),
    path("<int:pk>/", CustomerDetailView.as_view(), name="customers_detail"),
    path("<int:pk>/edit/", CustomerUpdateView.as_view(), name="customers_update"),
    path("<int:pk>/delete/", CustomerDeleteView.as_view(), name="customers_delete"),
]
