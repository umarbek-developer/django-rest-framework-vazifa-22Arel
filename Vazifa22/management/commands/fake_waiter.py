import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Waiter

fake = Faker()

class Command(BaseCommand):
    help = "Waiter uchun fake data"

    def handle(self, *args, **kwargs):
        for _ in range(8):
            stol_raqamlari = ", ".join([str(random.randint(1, 20)) for _ in range(random.randint(2, 5))])
            Waiter.objects.create(
                ismi=fake.first_name(),
                familya=fake.last_name(),
                stol_raqamlari=stol_raqamlari,
                tajribasi=random.randint(1, 15),
                reytingi=round(random.uniform(3.0, 5.0), 1),
            )
        self.stdout.write(self.style.SUCCESS("8 ta Waiter yaratildi"))