import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Building

fake = Faker()

class Command(BaseCommand):
    help = "Building uchun fake data"

    def handle(self, *args, **kwargs):
        turlari = ["Turar-joy", "Tijorat", "Aralash", "Ofis", "Sanoat"]
        for _ in range(8):
            Building.objects.create(
                nomi=fake.company() + " binosi",
                qavatlar_soni=random.randint(2, 25),
                qurilgan_yili=random.randint(1960, 2024),
                manzili=fake.address(),
                turi=random.choice(turlari),
            )
        self.stdout.write(self.style.SUCCESS("8 ta Building yaratildi"))