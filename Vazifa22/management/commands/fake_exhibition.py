import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Exhibition

fake = Faker()

class Command(BaseCommand):
    help = "Exhibition uchun fake data"

    def handle(self, *args, **kwargs):
        mavzular = ["Zamonaviy san'at", "Fotografiya", "Tarix", "Tabiat",
                    "Texnologiya", "Milliy madaniyat", "Haykaltaroshlik"]
        for _ in range(8):
            Exhibition.objects.create(
                nomi=fake.bs().title() + " Ko'rgazmasi",
                sana=fake.date_between(start_date="-6m", end_date="+6m"),
                chipta_narxi=round(random.uniform(10_000, 100_000), 2),
                mavzusi=random.choice(mavzular),
                tashkilotchi=fake.company(),
            )
        self.stdout.write(self.style.SUCCESS("8 ta Exhibition yaratildi"))