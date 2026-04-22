import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Land

fake = Faker()

class Command(BaseCommand):
    help = "Land uchun fake data"

    def handle(self, *args, **kwargs):
        turlari = ["qishloq_xojaligi", "turar_joy"]
        for _ in range(10):
            Land.objects.create(
                maydoni=round(random.uniform(2, 100), 1),
                turi=random.choice(turlari),
                manzili=fake.address(),
                kadastr_raqami=fake.bothify("KAD-####-####-####"),
            )
        self.stdout.write(self.style.SUCCESS("10 ta Land yaratildi"))