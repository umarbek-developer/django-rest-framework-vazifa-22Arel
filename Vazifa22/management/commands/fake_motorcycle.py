import random
from django.core.management.base import BaseCommand
from Vazifa22.models import Motorcycle

class Command(BaseCommand):
    help = "Motorcycle uchun fake data"

    def handle(self, *args, **kwargs):
        markalar = ["Yamaha", "Honda", "Kawasaki", "Suzuki", "Ducati", "BMW", "Harley-Davidson"]
        modellar = ["R1", "CBR", "Ninja", "GSX", "Monster", "GS", "Sportster"]
        ranglar = ["Qora", "Qizil", "Ko'k", "Oq", "Yashil", "Sariq"]
        for _ in range(10):
            Motorcycle.objects.create(
                markasi=random.choice(markalar),
                modeli=random.choice(modellar),
                kubaturasi=random.choice([125, 250, 400, 600, 750, 1000, 1200]),
                rangi=random.choice(ranglar),
                narxi=round(random.uniform(3_000_000, 50_000_000), 2),
            )
        self.stdout.write(self.style.SUCCESS("10 ta Motorcycle yaratildi"))