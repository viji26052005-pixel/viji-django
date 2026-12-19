import os
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()


class Command(BaseCommand):
    help = "Create a new admin user"

    def handle(self, *args, **kwargs):

        username = os.environ.get("ADMIN_USERNAME")
        password = os.environ.get("ADMIN_PASSWORD")

        if not username or not password:
            self.stdout.write("Admin environment variables missing")
            return

        if User.objects.filter(username=username).exists():
            self.stdout.write("Admin username already exists")
            return

        User.objects.create_superuser(
            username=username,
            password=password
        )

        self.stdout.write("Admin created successfully")