"""File contains test cases for customers views app."""

from datetime import date

import pytest
from django.urls import reverse

from backend.contracts.models import Contract
from backend.customers.models import Customer
from backend.leads.models import Lead


@pytest.mark.django_db
def test_customers_list_view(client, staff_user):
    client.force_login(staff_user)
    url = reverse("customers:customers_list")
    response = client.get(url)
    assert response.status_code == 200
    assert "customers" in response.context


@pytest.mark.django_db
def test_customer_detail_view(client, staff_user, customer):
    client.force_login(staff_user)
    url = reverse("customers:customers_detail", kwargs={"pk": customer.pk})
    response = client.get(url)
    assert response.status_code == 200
    assert response.context["object"] == customer


@pytest.mark.django_db
def test_customer_create_view(client, staff_user, advertisement, contract):
    client.force_login(staff_user)
    url = reverse("customers:customers_create")
    lead = Lead.objects.create(
        full_name="Test Testovich",
        phone="8999999999999",
        email="test@test.ru",
        ads=advertisement,
    )
    data = {
        "lead": lead.pk,
        "contract": contract.pk,
    }
    response = client.post(url, data)
    assert response.status_code == 302
    assert Customer.objects.filter(lead=lead).exists()


@pytest.mark.django_db
def test_customer_update_view(client, staff_user, product, customer):
    client.force_login(staff_user)
    url = reverse("customers:customers_update", kwargs={"pk": customer.pk})
    contract = Contract.objects.create(
        title="test contract",
        product=product,
        start_date=date(year=2025, month=9, day=12),
        end_date=date(year=2025, month=9, day=13),
        amount=20,
    )
    data = {
        "contract": contract.pk,
    }
    response = client.post(url, data)
    assert response.status_code == 302
    customer.refresh_from_db()
    assert customer.contract == contract


@pytest.mark.django_db
def test_customer_delete_view(client, staff_user, customer):
    client.force_login(staff_user)
    url = reverse("customers:customers_delete", kwargs={"pk": customer.pk})
    response = client.post(url)
    assert response.status_code == 302
    assert not Customer.objects.filter(pk=customer.pk).exists()


@pytest.mark.django_db
def test_permission_required(client, user, customer):
    client.force_login(user)

    urls = [
        reverse("customers:customers_list"),
        reverse("customers:customers_detail", kwargs={"pk": customer.pk}),
        reverse("customers:customers_create"),
        reverse("customers:customers_update", kwargs={"pk": customer.pk}),
        reverse("customers:customers_delete", kwargs={"pk": customer.pk}),
    ]

    for url in urls:
        response = client.get(url)
        assert response.status_code in (302, 403)
