import os

from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from access.models import User
from access.roles import Role


FIXTURES = (
    ("hr@surge.example", Role.HR, "SURGE_HR_TEST_PASSWORD"),
    ("employee@surge.example", Role.EMPLOYEE, "SURGE_EMPLOYEE_TEST_PASSWORD"),
)


class Command(BaseCommand):
    help = "Create or refresh the two synthetic EDELP-3 login accounts."

    @transaction.atomic
    def handle(self, *args, **options):
        for email, role, password_key in FIXTURES:
            password = os.environ.get(password_key)
            if not password:
                raise CommandError(f"Set {password_key} to the synthetic account password.")

            group, _ = Group.objects.get_or_create(name=role)
            user, _ = User.objects.get_or_create(email=email)
            user.set_password(password)
            user.save(update_fields=["password"])
            user.groups.set([group])

        self.stdout.write(self.style.SUCCESS("Seeded the synthetic HR and employee accounts."))
