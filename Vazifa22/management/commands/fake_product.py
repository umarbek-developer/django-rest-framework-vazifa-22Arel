import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Product

fake = Faker()

class Command(BaseCommand):
    help = "Product uchun fake data"

    def handle(self, *args, **kwargs):
        for _ in range(15):
            narx = round(random.uniform(10_000, 5_000_000), 2)
            Product.objects.create(
                nomi=fake.catch_phrase(),
                kodi=fake.bothify("PRD-####-??").upper(),
                narxi=narx,
                miqdori=random.randint(0, 500),
                ishlab_chiqaruvchi=fake.company(),
                chegirma_narxi=round(narx * random.uniform(0.7, 0.95), 2),
            )
        self.stdout.write(self.style.SUCCESS("15 ta Product yaratildi"))