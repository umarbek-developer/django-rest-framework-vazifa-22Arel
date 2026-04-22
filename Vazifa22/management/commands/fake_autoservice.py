import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import AutoService

fake = Faker()

class Command(BaseCommand):
    help = "AutoService uchun fake data"

    def handle(self, *args, **kwargs):
        muammolar = ["Dvigatel nosoz", "Tormoz ishlamaydi", "Moy almashtirish",
                     "Elektr muammo", "Shina almashtirish", "Konditsioner nosoz"]
        for _ in range(10):
            AutoService.objects.create(
                klient_ismi=fake.name(),
                mashina_raqami=fake.bothify("##?###??").upper(),
                muammo=random.choice(muammolar),
                usta_ismi=fake.name(),
                narxi=round(random.uniform(50_000, 2_000_000), 2),
            )
        self.stdout.write(self.style.SUCCESS("10 ta AutoService yaratildi"))