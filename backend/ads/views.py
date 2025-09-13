"""File contains custom view for ads app."""

from django.urls import reverse, reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from backend.ads.mixins import BaseAdsView
from backend.ads.models import Advertisement


class AdsListView(BaseAdsView, ListView):
    """View to display a list of all ads."""

    template_action = "list"
    context_object_name = "ads"
    permission_required = ()


class AdsDetailView(BaseAdsView, DetailView):
    """View to display detailed information about a single ads."""

    template_action = "detail"
    permission_required = "ads.view_advertisement"


class AdsUpdateView(BaseAdsView, UpdateView):
    """View to update an existing ads."""

    template_action = "edit"
    fields = "title", "product", "budget", "promotion_channel"
    permission_required = "ads.change_advertisement"

    def get_success_url(self):
        """Determine the URL to redirect to after successful ads update."""
        return reverse(
            "ads:ads_detail",
            kwargs={"pk": self.object.pk},
        )


class AdsCreateView(BaseAdsView, CreateView):
    """View to create a new ads."""

    template_action = "create"
    permission_required = "ads.add_advertisement"
    fields = "title", "product", "budget", "promotion_channel"
    success_url = reverse_lazy("ads:ads_list")


class AdsDeleteView(BaseAdsView, DeleteView):
    """View to delete an existing ads."""

    template_action = "delete"
    permission_required = "ads.delete_advertisement"
    success_url = reverse_lazy("ads:ads_list")


class AdsStatisticView(BaseAdsView, ListView):
    """View to watch ads statistic."""

    template_action = "statistic"
    context_object_name = "ads"
    permission_required = ()

    def get_queryset(self):
        """Return custom queryset."""
        return (
            Advertisement.objects.all()
            .select_related("product")
            .prefetch_related("leads")
        )
