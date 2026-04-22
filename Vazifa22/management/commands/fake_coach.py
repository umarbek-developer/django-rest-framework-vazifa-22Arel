import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Coach

fake = Faker()

class Command(BaseCommand):
    help = "Coach uchun fake data"

    def handle(self, *args, **kwargs):
        ixtisosliklar = ["Futbol", "Boks", "Kurash", "Tennis", "Suzish",
                         "Atletika", "Basketbol", "Voleybol"]
        for _ in range(10):
            Coach.objects.create(
                ismi=fake.first_name(),
                familya=fake.last_name(),
                tajribasi=random.randint(1, 30),
                ixtisosligi=random.choice(ixtisosliklar),
                oylik_maosh=round(random.uniform(2_000_000, 12_000_000), 2),
            )
        self.stdout.write(self.style.SUCCESS("10 ta Coach yaratildi"))