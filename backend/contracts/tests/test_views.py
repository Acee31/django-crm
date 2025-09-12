"""File contains test cases for contracts views app."""

from datetime import date

import pytest
from django.urls import reverse

from backend.contracts.models import Contract


@pytest.mark.django_db
def test_contracts_list_view(client, staff_user):
    client.force_login(staff_user)
    url = reverse("contracts:contracts_list")
    response = client.get(url)
    assert response.status_code == 200
    assert "contracts" in response.context


@pytest.mark.django_db
def test_contracts_detail_view(client, staff_user, contract):
    client.force_login(staff_user)
    url = reverse("contracts:contracts_detail", kwargs={"pk": contract.pk})
    response = client.get(url)
    assert response.status_code == 200
    assert response.context["object"] == contract


@pytest.mark.django_db
def test_contracts_create_view(client, staff_user, product):
    client.force_login(staff_user)
    url = reverse("contracts:contracts_create")
    data = {
        "title": "New Contract",
        "start_date": date(year=2025, month=9, day=12),
        "end_date": date(year=2025, month=9, day=13),
        "amount": 20,
        "product": product.pk,
    }
    response = client.post(url, data)
    assert response.status_code == 302
    assert Contract.objects.filter(title="New Contract").exists()


@pytest.mark.django_db
def test_contracts_create_view_fail(client, staff_user, product):
    client.force_login(staff_user)
    url = reverse("contracts:contracts_create")
    data = {
        "title": "New Contract",
        "start_date": date(year=2025, month=9, day=12),
        "end_date": date(year=2025, month=9, day=11),
        "amount": 20,
        "product": product.pk,
    }
    response = client.post(url, data)
    assert response.status_code == 200
    assert "End date must be later than start date." in response.content.decode()
    assert not Contract.objects.filter(title="New Contract").exists()


@pytest.mark.django_db
def test_contracts_update_view(client, staff_user, product, contract):
    client.force_login(staff_user)
    url = reverse("contracts:contracts_update", kwargs={"pk": contract.pk})
    data = {
        "title": "Updated",
        "product": product.pk,
        "amount": contract.amount,
        "start_date": contract.start_date,
        "end_date": contract.end_date,
    }
    response = client.post(url, data)
    assert response.status_code == 302
    contract.refresh_from_db()
    assert contract.title == "Updated"


@pytest.mark.django_db
def test_contracts_delete_view(client, staff_user, contract):
    client.force_login(staff_user)
    url = reverse("contracts:contracts_delete", kwargs={"pk": contract.pk})
    response = client.post(url)
    assert response.status_code == 302
    assert not Contract.objects.filter(pk=contract.pk).exists()


@pytest.mark.django_db
def test_permission_required(client, user, contract):
    client.force_login(user)

    urls = [
        reverse("contracts:contracts_list"),
        reverse("contracts:contracts_detail", kwargs={"pk": contract.pk}),
        reverse("contracts:contracts_create"),
        reverse("contracts:contracts_update", kwargs={"pk": contract.pk}),
        reverse("contracts:contracts_delete", kwargs={"pk": contract.pk}),
    ]

    for url in urls:
        response = client.get(url)
        assert response.status_code in (302, 403)
