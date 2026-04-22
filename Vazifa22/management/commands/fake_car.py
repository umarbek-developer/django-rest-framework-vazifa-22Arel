import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Car

fake = Faker()

class Command(BaseCommand):
    help = "Car uchun fake data"

    def handle(self, *args, **kwargs):
        markalar = ["Chevrolet", "Toyota", "Hyundai", "Kia", "BMW", "Mercedes", "Honda", "Nexia"]
        modellar = ["Malibu", "Camry", "Elantra", "Rio", "X5", "E220", "Civic", "3"]
        ranglar = ["Oq", "Qora", "Kumush", "Ko'k", "Qizil", "Yashil"]
        for _ in range(12):
            Car.objects.create(
                markasi=random.choice(markalar),
                modeli=random.choice(modellar),
                rangi=random.choice(ranglar),
                davlat_raqami=fake.bothify("##?###??").upper(),
                yili=random.randint(2000, 2024),
            )
        self.stdout.write(self.style.SUCCESS("12 ta Car yaratildi"))