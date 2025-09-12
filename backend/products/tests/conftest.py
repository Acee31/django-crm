"""Fixtures for tests products app."""

import pytest
from django.contrib.auth.models import Permission, User

from backend.products.models import Product


@pytest.fixture
def user(db):
    """Create a regular user."""
    return User.objects.create_user(username="testuser", password="password")


@pytest.fixture
def staff_user(db):
    """Create a staff user with all product permissions."""
    user = User.objects.create_user(
        username="staffuser", password="password", is_staff=True
    )
    perms = Permission.objects.filter(
        codename__in=["view_product", "add_product", "change_product", "delete_product"]
    )
    user.user_permissions.set(perms)
    return user


@pytest.fixture
def product(db):
    """Create a sample product."""
    return Product.objects.create(title="Test Product", description="Desc", price=10)
