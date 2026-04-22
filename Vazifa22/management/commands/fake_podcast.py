import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Podcast

fake = Faker()

class Command(BaseCommand):
    help = "Podcast uchun fake data"

    def handle(self, *args, **kwargs):
        platformalar = ["Spotify", "Apple Podcasts", "YouTube", "Telegram", "SoundCloud"]
        mavzular = ["Texnologiya", "Biznes", "Sog'liq", "Ta'lim", "Psixologiya",
                    "Tarix", "Moliya", "Sport", "San'at", "Ilm-fan"]
        for _ in range(10):
            Podcast.objects.create(
                nomi=fake.bs().title() + " Podcast",
                mavzusi=random.choice(mavzular),
                muallif=fake.name(),
                qismlar_soni=random.randint(5, 200),
                platforma=random.choice(platformalar),
            )
        self.stdout.write(self.style.SUCCESS("10 ta Podcast yaratildi"))