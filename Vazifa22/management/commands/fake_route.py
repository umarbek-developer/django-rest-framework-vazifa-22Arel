import random
from django.core.management.base import BaseCommand
from Vazifa22.models import Route

class Command(BaseCommand):
    help = "Route uchun fake data"

    def handle(self, *args, **kwargs):
        shaharlar = ["Toshkent", "Samarqand", "Buxoro", "Namangan", "Andijon",
                     "Farg'ona", "Qarshi", "Termiz", "Nukus", "Urganch"]
        used = set()
        count = 0
        while count < 10:
            a, b = random.sample(shaharlar, 2)
            pair = tuple(sorted([a, b]))
            if pair not in used:
                used.add(pair)
                Route.objects.create(
                    boshlangich_nuqta=a,
                    yakuniy_nuqta=b,
                    masofa=round(random.uniform(50, 900), 1),
                    davomiyligi=random.randint(60, 600),
                )
                count += 1
        self.stdout.write(self.style.SUCCESS("10 ta Route yaratildi"))