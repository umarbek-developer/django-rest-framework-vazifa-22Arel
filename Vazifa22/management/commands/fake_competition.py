import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Competition

fake = Faker()

class Command(BaseCommand):
    help = "Competition uchun fake data"

    def handle(self, *args, **kwargs):
        for _ in range(10):
            Competition.objects.create(
                nomi=fake.bs().capitalize() + " Championship",
                sana=fake.date_between(start_date="-1y", end_date="+1y"),
                mukofot_jamgarmasi=round(random.uniform(1_000_000, 50_000_000), 2),
                manzili=fake.city(),
            )
        self.stdout.write(self.style.SUCCESS("10 ta Competition yaratildi"))