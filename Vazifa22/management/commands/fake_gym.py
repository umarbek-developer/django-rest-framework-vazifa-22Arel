import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Gym

fake = Faker()

class Command(BaseCommand):
    help = "Gym uchun fake data"

    def handle(self, *args, **kwargs):
        for _ in range(8):
            Gym.objects.create(
                nomi=fake.company() + " Sport",
                manzili=fake.address(),
                oylik_abonement_narxi=round(random.uniform(100_000, 800_000), 2),
                ish_vaqti=f"{random.randint(6,9)}:00 - {random.randint(21,23)}:00",
            )
        self.stdout.write(self.style.SUCCESS("8 ta Gym yaratildi"))