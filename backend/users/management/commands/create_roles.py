"""Provide a management command to create predefined user groups and assign permissions."""

from django.contrib.auth.models import Group, Permission
from django.core.management import BaseCommand


class Command(BaseCommand):
    """Create pre-defined groups roles with permissions."""

    help = "Create pre-defined groups roles with permissions"

    def handle(self, *args, **options):
        """Create roles and assign permissions."""
        roles = ["Operator", "Marketolog", "Manager"]

        for role in roles:
            group, created = Group.objects.get_or_create(name=role)
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created group: {role}"))

        non_delete_perms = Permission.objects.exclude(codename__startswith="delete_")
        Group.objects.get(name="Operator").permissions.set(
            non_delete_perms.filter(content_type__app_label="leads")
        )
        Group.objects.get(name="Marketolog").permissions.set(
            non_delete_perms.filter(content_type__app_label__in=["products", "ads"])
        )
        Group.objects.get(name="Manager").permissions.set(
            non_delete_perms.filter(
                content_type__app_label__in=["contracts", "leads", "customers"]
            )
        )

        self.stdout.write(
            self.style.SUCCESS("Roles and permissions successfully assigned!")
        )
