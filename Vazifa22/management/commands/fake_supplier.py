import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Supplier

fake = Faker()

class Command(BaseCommand):
    help = "Supplier uchun fake data"

    def handle(self, *args, **kwargs):
        for _ in range(8):
            Supplier.objects.create(
                kompaniya_nomi=fake.company(),
                masul_shaxs=fake.name(),
                telefon=fake.numerify("+998-9#-###-##-##"),
                yetkazish_muddati=random.randint(1, 30),
            )
        self.stdout.write(self.style.SUCCESS("8 ta Supplier yaratildi"))