import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Dish

fake = Faker()

class Command(BaseCommand):
    help = "Dish uchun fake data"

    def handle(self, *args, **kwargs):
        taomlar = ["Osh", "Shurpa", "Lag'mon", "Manti", "Somsa", "Dimlama",
                   "Norin", "Mastava", "Chuchvara", "Tandir kabob", "Qovurma", "Dolma"]
        for taom in taomlar:
            Dish.objects.create(
                nomi=taom,
                tarkibi=fake.sentence(nb_words=6),
                narxi=round(random.uniform(15_000, 120_000), 2),
                kaloriyasi=random.randint(200, 900),
                tayyorlanish_vaqti=random.randint(10, 60),
            )
        self.stdout.write(self.style.SUCCESS("12 ta Dish yaratildi"))