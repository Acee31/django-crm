"""File contains test cases for ads views app."""

import pytest
from django.urls import reverse

from backend.ads.models import Advertisement


@pytest.mark.django_db
def test_ads_list_view(client, staff_user):
    client.force_login(staff_user)
    url = reverse("ads:ads_list")
    response = client.get(url)
    assert response.status_code == 200
    assert "ads" in response.context


@pytest.mark.django_db
def test_ads_detail_view(client, staff_user, advertisement):
    client.force_login(staff_user)
    url = reverse("ads:ads_detail", kwargs={"pk": advertisement.pk})
    response = client.get(url)
    assert response.status_code == 200
    assert response.context["object"] == advertisement


@pytest.mark.django_db
def test_ads_create_view(client, staff_user, product):
    client.force_login(staff_user)
    url = reverse("ads:ads_create")
    data = {
        "title": "New Advertisement",
        "promotion_channel": Advertisement.PromotionChannel.SOCIAL_MEDIA,
        "budget": 20,
        "product": product.pk,
    }
    response = client.post(url, data)
    assert response.status_code == 302
    assert Advertisement.objects.filter(title="New Advertisement").exists()


@pytest.mark.django_db
def test_product_update_view(client, staff_user, product, advertisement):
    client.force_login(staff_user)
    url = reverse("ads:ads_update", kwargs={"pk": advertisement.pk})
    data = {
        "title": "Updated",
        "product": product.pk,
        "budget": advertisement.budget,
        "promotion_channel": advertisement.promotion_channel,
    }
    response = client.post(url, data)
    assert response.status_code == 302
    advertisement.refresh_from_db()
    assert advertisement.title == "Updated"


@pytest.mark.django_db
def test_product_delete_view(client, staff_user, advertisement):
    client.force_login(staff_user)
    url = reverse("ads:ads_delete", kwargs={"pk": advertisement.pk})
    response = client.post(url)
    assert response.status_code == 302
    assert not Advertisement.objects.filter(pk=advertisement.pk).exists()


@pytest.mark.django_db
def test_permission_required(client, user, advertisement):
    client.force_login(user)

    urls = [
        reverse("ads:ads_list"),
        reverse("ads:ads_detail", kwargs={"pk": advertisement.pk}),
        reverse("ads:ads_create"),
        reverse("ads:ads_update", kwargs={"pk": advertisement.pk}),
        reverse("ads:ads_delete", kwargs={"pk": advertisement.pk}),
    ]

    for url in urls:
        response = client.get(url)
        assert response.status_code in (302, 403)
