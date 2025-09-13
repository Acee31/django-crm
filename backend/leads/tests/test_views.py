"""File contains test cases for contracts views app."""

import pytest
from django.urls import reverse

from backend.leads.models import Lead


@pytest.mark.django_db
def test_leads_list_view(client, staff_user):
    client.force_login(staff_user)
    url = reverse("leads:leads_list")
    response = client.get(url)
    assert response.status_code == 200
    assert "leads" in response.context


@pytest.mark.django_db
def test_lead_detail_view(client, staff_user, lead):
    client.force_login(staff_user)
    url = reverse("leads:leads_detail", kwargs={"pk": lead.pk})
    response = client.get(url)
    assert response.status_code == 200
    assert response.context["object"] == lead


@pytest.mark.django_db
def test_lead_create_view(client, staff_user, lead, advertisement):
    client.force_login(staff_user)
    url = reverse("leads:leads_create")
    data = {
        "full_name": "test testovich",
        "phone": "89999999992",
        "email": "test@test.ru",
        "ads": advertisement.pk,
    }
    response = client.post(url, data)
    assert response.status_code == 302
    assert Lead.objects.filter(full_name="test testovich").exists()


@pytest.mark.django_db
def test_lead_update_view(client, staff_user, advertisement, lead):
    client.force_login(staff_user)
    url = reverse("leads:leads_update", kwargs={"pk": lead.pk})
    data = {
        "full_name": "Updated",
        "ads": advertisement.pk,
        "phone": lead.phone,
        "email": lead.email,
    }
    response = client.post(url, data)
    assert response.status_code == 302
    lead.refresh_from_db()
    assert lead.full_name == "Updated"


@pytest.mark.django_db
def test_lead_delete_view(client, staff_user, lead):
    client.force_login(staff_user)
    url = reverse("leads:leads_delete", kwargs={"pk": lead.pk})
    response = client.post(url)
    assert response.status_code == 302
    assert not Lead.objects.filter(pk=lead.pk).exists()


@pytest.mark.django_db
def test_permission_required(client, user, lead):
    client.force_login(user)

    urls = [
        reverse("leads:leads_list"),
        reverse("leads:leads_detail", kwargs={"pk": lead.pk}),
        reverse("leads:leads_create"),
        reverse("leads:leads_update", kwargs={"pk": lead.pk}),
        reverse("leads:leads_delete", kwargs={"pk": lead.pk}),
    ]

    for url in urls:
        response = client.get(url)
        assert response.status_code in (302, 403)
