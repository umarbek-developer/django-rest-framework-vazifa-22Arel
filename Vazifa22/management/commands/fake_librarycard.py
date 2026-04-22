import random
from datetime import timedelta
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import LibraryCard

fake = Faker()

class Command(BaseCommand):
    help = "LibraryCard uchun fake data"

    def handle(self, *args, **kwargs):
        for _ in range(10):
            berilgan = fake.date_between(start_date="-2y", end_date="today")
            LibraryCard.objects.create(
                student_id=random.randint(1, 100),
                berilgan_sana=berilgan,
                amal_qilish_muddati=berilgan + timedelta(days=365),
            )
        self.stdout.write(self.style.SUCCESS("10 ta LibraryCard yaratildi"))