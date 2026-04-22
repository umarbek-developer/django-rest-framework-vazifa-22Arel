import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Doctor

fake = Faker()

class Command(BaseCommand):
    help = "Doctor uchun fake data"

    def handle(self, *args, **kwargs):
        mutaxassisliklar = ["Terapevt", "Jarroh", "Kardiolog", "Nevropatolog",
                            "Stomatolog", "Dermatolog", "Pediatr", "Oftalmolog"]
        darajalar = ["junior", "senior", "bosh"]
        for _ in range(10):
            Doctor.objects.create(
                ismi=fake.first_name(),
                familyasi=fake.last_name(),
                mutaxassisligi=random.choice(mutaxassisliklar),
                xona_raqami=str(random.randint(100, 320)),
                tajribasi=random.randint(1, 35),
                mutaxassis_darajasi=random.choice(darajalar),
            )
        self.stdout.write(self.style.SUCCESS("10 ta Doctor yaratildi"))