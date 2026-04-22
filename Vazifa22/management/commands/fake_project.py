import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Project

fake = Faker()

class Command(BaseCommand):
    help = "Project uchun fake data"

    def handle(self, *args, **kwargs):
        holatlar = ["rejalashtirilgan", "jarayonda", "yakunlangan"]
        for _ in range(10):
            Project.objects.create(
                nomi=fake.bs().title(),
                muddat=fake.date_between(start_date="-6m", end_date="+1y"),
                byudjet=round(random.uniform(5_000_000, 500_000_000), 2),
                masul_shaxs=fake.name(),
                holati=random.choice(holatlar),
            )
        self.stdout.write(self.style.SUCCESS("10 ta Project yaratildi"))