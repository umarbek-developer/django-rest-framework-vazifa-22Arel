import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Athlete

fake = Faker()

class Command(BaseCommand):
    help = "Athlete uchun fake data"

    def handle(self, *args, **kwargs):
        sport_turlari = ["Futbol", "Boks", "Kurash", "Tennis", "Suzish",
                         "Yugurish", "Basketbol", "Voleybol", "Judo", "Karate"]
        for _ in range(12):
            Athlete.objects.create(
                ismi=fake.first_name(),
                familya=fake.last_name(),
                sport_turi=random.choice(sport_turlari),
                boyi=round(random.uniform(155, 210), 1),
                vazni=round(random.uniform(50, 120), 1),
            )
        self.stdout.write(self.style.SUCCESS("12 ta Athlete yaratildi"))