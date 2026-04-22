import random
from django.core.management.base import BaseCommand
from Vazifa22.models import HotelRoom

class Command(BaseCommand):
    help = "HotelRoom uchun fake data"

    def handle(self, *args, **kwargs):
        turlari = ["Standart", "Lyuks", "Deluxe", "Suite", "Prezident"]
        for i in range(1, 16):
            HotelRoom.objects.create(
                raqami=str(100 + i),
                qavat=random.randint(1, 10),
                turi=random.choice(turlari),
                narxi=round(random.uniform(200_000, 2_000_000), 2),
                band_holati=random.choice([True, False]),
            )
        self.stdout.write(self.style.SUCCESS("15 ta HotelRoom yaratildi"))