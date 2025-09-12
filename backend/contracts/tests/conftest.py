"""Fixtures for tests contracts app."""

from datetime import date

import pytest
from django.contrib.auth.models import Permission, User

from backend.contracts.models import Contract
from backend.products.models import Product


@pytest.fixture
def user(db):
    """Create a regular user."""
    return User.objects.create_user(username="testuser", password="password")


@pytest.fixture
def staff_user(db):
    """Create a staff user with all contract permissions."""
    user = User.objects.create_user(
        username="staffuser", password="password", is_staff=True
    )
    perms = Permission.objects.filter(
        codename__in=[
            "view_contract",
            "add_contract",
            "change_contract",
            "delete_contract",
        ]
    )
    user.user_permissions.set(perms)
    return user


@pytest.fixture
def product(db):
    """Create a sample product."""
    return Product.objects.create(title="Test Product", description="Desc", price=10)


@pytest.fixture
def contract(db, product):
    """Create a sample contract."""
    return Contract.objects.create(
        title="Test Contract",
        amount=10,
        product=product,
        start_date=date(year=2025, month=9, day=12),
        end_date=date(year=2025, month=9, day=13),
    )
