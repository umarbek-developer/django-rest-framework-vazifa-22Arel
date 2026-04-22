import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import SparePart

fake = Faker()

class Command(BaseCommand):
    help = "SparePart uchun fake data"

    def handle(self, *args, **kwargs):
        qismlar = ["Tormoz padi", "Moy filtri", "Havo filtri", "Svecha",
                   "Amortizator", "Akkumulyator", "Generator", "Radiator"]
        mashinalar = ["Chevrolet Malibu", "Toyota Camry", "Nexia 3", "Hyundai Elantra"]
        for _ in range(12):
            SparePart.objects.create(
                nomi=random.choice(qismlar),
                qaysi_mashinaga=random.choice(mashinalar),
                zavod_kodi=fake.bothify("SP-####-??").upper(),
                narxi=round(random.uniform(20_000, 1_500_000), 2),
                kafolati=random.choice([3, 6, 12, 24]),
            )
        self.stdout.write(self.style.SUCCESS("12 ta SparePart yaratildi"))