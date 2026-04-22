import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Order

fake = Faker()

class Command(BaseCommand):
    help = "Order uchun fake data"

    def handle(self, *args, **kwargs):
        tolov_turlari = ["naqd", "karta", "online"]
        for _ in range(15):
            Order.objects.create(
                mijoz_id=random.randint(1, 10),
                sana=fake.date_between(start_date="-1y", end_date="today"),
                umumiy_summa=round(random.uniform(50_000, 5_000_000), 2),
                tolov_turi=random.choice(tolov_turlari),
            )
        self.stdout.write(self.style.SUCCESS("15 ta Order yaratildi"))