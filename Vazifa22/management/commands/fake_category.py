from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Category

fake = Faker()

class Command(BaseCommand):
    help = "Category uchun fake data"

    def handle(self, *args, **kwargs):
        kategoriyalar = ["Elektronika", "Kiyim", "Oziq-ovqat", "Sport", "Kitoblar",
                         "Uy-ro'zg'or", "Avtomobil", "Go'zallik", "O'yinchoqlar", "Mebel"]
        for kat in kategoriyalar:
            Category.objects.create(
                nomi=kat,
                tavsifi=fake.sentence(),
                rasm_url=fake.image_url(),
            )
        self.stdout.write(self.style.SUCCESS("10 ta Category yaratildi"))