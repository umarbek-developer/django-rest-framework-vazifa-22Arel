import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Group

fake = Faker()

class Command(BaseCommand):
    help = "Group uchun fake data"

    def handle(self, *args, **kwargs):
        yonalishlar = ["Dasturlash", "Dizayn", "Marketing", "Iqtisodiyot", "Tibbiyot"]
        for _ in range(10):
            Group.objects.create(
                nomi=f"Guruh-{fake.bothify('##??').upper()}",
                yonalishi=random.choice(yonalishlar),
                ochilgan_sana=fake.date_between(start_date="-3y", end_date="today"),
                talabalar_soni=random.randint(10, 40),
            )
        self.stdout.write(self.style.SUCCESS("10 ta Group yaratildi"))