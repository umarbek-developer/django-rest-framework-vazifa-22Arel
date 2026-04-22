import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Driver

fake = Faker()

class Command(BaseCommand):
    help = "Driver uchun fake data"

    def handle(self, *args, **kwargs):
        toifalar = ["A", "B", "C", "D", "BC", "BD"]
        for _ in range(10):
            Driver.objects.create(
                ismi=fake.first_name(),
                familyasi=fake.last_name(),
                guvohnoma_toifasi=random.choice(toifalar),
                tajribasi=random.randint(1, 25),
                reytingi=round(random.uniform(3.0, 5.0), 1),
                bonus=round(random.uniform(100_000, 1_000_000), 2),
            )
        self.stdout.write(self.style.SUCCESS("10 ta Driver yaratildi"))