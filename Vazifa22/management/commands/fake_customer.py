import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Customer

fake = Faker()

class Command(BaseCommand):
    help = "Customer uchun fake data"

    def handle(self, *args, **kwargs):
        for _ in range(10):
            Customer.objects.create(
                ismi=fake.first_name(),
                familyasi=fake.last_name(),
                telefon=fake.numerify("+998-9#-###-##-##"),
                manzili=fake.address(),
                jami_xaridi=round(random.uniform(0, 10_000_000), 2),
            )
        self.stdout.write(self.style.SUCCESS("10 ta Customer yaratildi"))