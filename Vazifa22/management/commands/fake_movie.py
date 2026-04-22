import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Movie

fake = Faker()

class Command(BaseCommand):
    help = "Movie uchun fake data"

    def handle(self, *args, **kwargs):
        janrlar = ["Drama", "Komediya", "Triller", "Fantastika", "Animatsiya",
                   "Detektiv", "Romantik", "Tarixiy", "Jangari", "Qo'rqinchli"]
        rejissyorlar = ["Nolan", "Spielberg", "Tarantino", "Kubrick", "Fincher",
                        "Villeneuve", "Scorsese", "Cameron", "Scott", "Coen"]
        for _ in range(12):
            Movie.objects.create(
                nomi=fake.catch_phrase().title(),
                janri=random.choice(janrlar),
                rejissyor=random.choice(rejissyorlar),
                davomiyligi=random.randint(70, 210),
                chiqish_yili=random.randint(1980, 2024),
            )
        self.stdout.write(self.style.SUCCESS("12 ta Movie yaratildi"))