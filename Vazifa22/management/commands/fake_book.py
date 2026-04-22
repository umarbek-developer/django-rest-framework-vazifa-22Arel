import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Book

fake = Faker()

class Command(BaseCommand):
    help = "Book uchun fake data"

    def handle(self, *args, **kwargs):
        janrlar = ["Roman", "Detektiv", "Ilmiy", "Biografiya", "Fantastika",
                   "Tarix", "Falsafa", "Psixologiya", "Bolalar", "She'riyat"]
        nashriyotlar = ["Sharq", "O'zbekiston", "Yangi asr avlodi", "TDIU", "Klassika"]
        for _ in range(12):
            Book.objects.create(
                nomi=fake.catch_phrase().title(),
                muallif=fake.name(),
                betlar_soni=random.randint(80, 900),
                janri=random.choice(janrlar),
                nashriyot=random.choice(nashriyotlar),
            )
        self.stdout.write(self.style.SUCCESS("12 ta Book yaratildi"))