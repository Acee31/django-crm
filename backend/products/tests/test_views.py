"""File contains test cases for products views app."""

import pytest
from django.urls import reverse

from backend.products.models import Product


@pytest.mark.django_db
def test_products_list_view(client, staff_user):
    client.force_login(staff_user)
    url = reverse("products:products_list")
    response = client.get(url)
    assert response.status_code == 200
    assert "products" in response.context


@pytest.mark.django_db
def test_product_detail_view(client, staff_user, product):
    client.force_login(staff_user)
    url = reverse("products:product_detail", kwargs={"pk": product.pk})
    response = client.get(url)
    assert response.status_code == 200
    assert response.context["object"] == product


@pytest.mark.django_db
def test_product_create_view(client, staff_user):
    client.force_login(staff_user)
    url = reverse("products:product_create")
    data = {"title": "New Product", "description": "New Desc", "price": 20}
    response = client.post(url, data)
    assert response.status_code == 302
    assert Product.objects.filter(title="New Product").exists()


@pytest.mark.django_db
def test_product_update_view(client, staff_user, product):
    client.force_login(staff_user)
    url = reverse("products:product_update", kwargs={"pk": product.pk})
    data = {
        "title": "Updated",
        "description": product.description,
        "price": product.price,
    }
    response = client.post(url, data)
    assert response.status_code == 302
    product.refresh_from_db()
    assert product.title == "Updated"


@pytest.mark.django_db
def test_product_delete_view(client, staff_user, product):
    client.force_login(staff_user)
    url = reverse("products:product_delete", kwargs={"pk": product.pk})
    response = client.post(url)
    assert response.status_code == 302
    assert not Product.objects.filter(pk=product.pk).exists()


@pytest.mark.django_db
def test_permission_required(client, user, product):
    client.force_login(user)

    urls = [
        reverse("products:products_list"),
        reverse("products:product_detail", kwargs={"pk": product.pk}),
        reverse("products:product_create"),
        reverse("products:product_update", kwargs={"pk": product.pk}),
        reverse("products:product_delete", kwargs={"pk": product.pk}),
    ]

    for url in urls:
        response = client.get(url)
        assert response.status_code in (302, 403)
