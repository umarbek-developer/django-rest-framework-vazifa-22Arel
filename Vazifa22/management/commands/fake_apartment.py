import random
from django.core.management.base import BaseCommand
from Vazifa22.models import Apartment

class Command(BaseCommand):
    help = "Apartment uchun fake data"

    def handle(self, *args, **kwargs):
        for i in range(1, 16):
            Apartment.objects.create(
                uy_raqami=str(i),
                xonalar_soni=random.randint(1, 5),
                maydoni=round(random.uniform(30, 200), 1),
                qavat=random.randint(1, 16),
                narxi=round(random.uniform(50_000_000, 500_000_000), 2),
            )
        self.stdout.write(self.style.SUCCESS("15 ta Apartment yaratildi"))