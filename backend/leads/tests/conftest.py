"""Fixtures for tests leads app."""

import pytest
from django.contrib.auth.models import Permission, User

from backend.ads.models import Advertisement
from backend.leads.models import Lead
from backend.products.models import Product


@pytest.fixture
def user(db):
    """Create a regular user."""
    return User.objects.create_user(username="testuser", password="password")


@pytest.fixture
def staff_user(db):
    """Create a staff user with all leads permissions."""
    user = User.objects.create_user(
        username="staffuser", password="password", is_staff=True
    )
    perms = Permission.objects.filter(
        codename__in=[
            "view_lead",
            "add_lead",
            "change_lead",
            "delete_lead",
        ]
    )
    user.user_permissions.set(perms)
    return user


@pytest.fixture
def product(db):
    """Create a sample product."""
    return Product.objects.create(title="Test Product", description="Desc", price=10)


@pytest.fixture
def advertisement(db, product):
    """Create a sample advertisement."""
    return Advertisement.objects.create(
        title="Test Advertisement",
        promotion_channel=Advertisement.PromotionChannel.EMAIL,
        budget=10,
        product=product,
    )


@pytest.fixture
def lead(db, advertisement):
    """Create a sample lead."""
    return Lead.objects.create(
        full_name="Test Lead",
        ads=advertisement,
        phone="89999999999",
        email="test@test.ru",
    )
