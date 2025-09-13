"""File contains URL configuration for ads app."""

from django.urls import path

from backend.ads.views import (
    AdsCreateView,
    AdsDeleteView,
    AdsDetailView,
    AdsListView,
    AdsStatisticView,
    AdsUpdateView,
)

app_name = "ads"

urlpatterns = [
    path("", AdsListView.as_view(), name="ads_list"),
    path("new/", AdsCreateView.as_view(), name="ads_create"),
    path("<int:pk>/", AdsDetailView.as_view(), name="ads_detail"),
    path("<int:pk>/edit/", AdsUpdateView.as_view(), name="ads_update"),
    path("<int:pk>/delete/", AdsDeleteView.as_view(), name="ads_delete"),
    path("statistic/", AdsStatisticView.as_view(), name="ads_statistic"),
]
