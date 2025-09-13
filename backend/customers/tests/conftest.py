"""Fixtures for tests customers app."""

from datetime import date

import pytest
from django.contrib.auth.models import Permission, User

from backend.ads.models import Advertisement
from backend.contracts.models import Contract
from backend.customers.models import Customer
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
            "view_customer",
            "add_customer",
            "change_customer",
            "delete_customer",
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


@pytest.fixture
def customer(db, lead, contract):
    """Create a sample customer."""
    return Customer.objects.create(
        lead=lead,
        contract=contract,
    )
