"""Fixtures for tests user app."""

import pytest
from django.contrib.auth.models import User


@pytest.fixture
def user(db):
    """Create user for tests."""
    return User.objects.create_user(username="testuser", password="123test")


@pytest.fixture
def auth_client(user, client):
    """Create auth client for tests."""
    client.force_login(user)
    return client
