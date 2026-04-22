import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Medicine

fake = Faker()

class Command(BaseCommand):
    help = "Medicine uchun fake data"

    def handle(self, *args, **kwargs):
        turlari = ["Antibiotik", "Vitamin", "Og'riq qoldiruvchi", "Yurak dori", "Antivirus"]
        for _ in range(12):
            Medicine.objects.create(
                nomi=fake.word().capitalize() + random.choice(["cin", "ol", "ex", "fen"]),
                dozasi=f"{random.choice([100, 250, 500, 1000])} mg",
                turi=random.choice(turlari),
                muddati=fake.date_between(start_date="today", end_date="+3y"),
                qollash_usuli=random.choice(["Ovqatdan keyin", "Ovqatdan oldin", "Uxlashdan oldin"]),
            )
        self.stdout.write(self.style.SUCCESS("12 ta Medicine yaratildi"))