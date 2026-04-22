import random
from django.core.management.base import BaseCommand
from Vazifa22.models import Laptop

class Command(BaseCommand):
    help = "Laptop uchun fake data"

    def handle(self, *args, **kwargs):
        brendlar = ["Dell", "HP", "Lenovo", "Apple", "Asus", "Acer", "MSI"]
        protsessorlar = ["Intel Core i5", "Intel Core i7", "Intel Core i9",
                         "AMD Ryzen 5", "AMD Ryzen 7", "Apple M2", "Apple M3"]
        for _ in range(10):
            Laptop.objects.create(
                brend=random.choice(brendlar),
                protsessor=random.choice(protsessorlar),
                ram_hajmi=random.choice([8, 16, 32, 64]),
                xotira=random.choice([256, 512, 1024, 2048]),
                narxi=round(random.uniform(3_000_000, 25_000_000), 2),
            )
        self.stdout.write(self.style.SUCCESS("10 ta Laptop yaratildi"))