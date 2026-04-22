import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Song

fake = Faker()

class Command(BaseCommand):
    help = "Song uchun fake data"

    def handle(self, *args, **kwargs):
        janrlar = ["Pop", "Rock", "Jazz", "Classical", "Hip-hop", "R&B", "Country", "Electronic"]
        for _ in range(12):
            Song.objects.create(
                nomi=fake.catch_phrase().title(),
                ijrochi=fake.name(),
                janri=random.choice(janrlar),
                davomiyligi=random.randint(120, 420),
                yili=random.randint(1990, 2024),
            )
        self.stdout.write(self.style.SUCCESS("12 ta Song yaratildi"))