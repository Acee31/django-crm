"""File contains test cases for users views app."""

import pytest
from django.urls import reverse


def test_login_view_redirects_authenticated_user(auth_client):
    url = reverse("users:login")
    response = auth_client.get(url)
    assert response.status_code == 302
    assert response.url == reverse("index")


def test_login_view_valid_cred(user, client):
    url = reverse("users:login")
    response = client.post(url, {"username": user.username, "password": "123test"})
    assert response.status_code == 302
    assert response.url == reverse("index")
    assert "_auth_user_id" in client.session


@pytest.mark.django_db
def test_login_view_invalid_cred(client):
    url = reverse("users:login")
    response = client.post(url, {"username": "fail", "password": "123test"})
    assert response.status_code == 200
    assert "Please enter a correct username and password" in response.content.decode()


def test_logout_view_redirects_to_login(auth_client, client):
    url = reverse("users:logout")
    response = auth_client.get(url)
    assert response.status_code == 302
    assert response.url == reverse("users:login")

    response = auth_client.get(reverse("index"))
    assert response.wsgi_request.user.is_authenticated is False

    response = client.get(reverse("index"))
    assert response.status_code == 302
    assert response.url == reverse("users:login")
