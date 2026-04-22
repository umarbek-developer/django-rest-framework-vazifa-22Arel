import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Grade

fake = Faker()

class Command(BaseCommand):
    help = "Grade uchun fake data"

    def handle(self, *args, **kwargs):
        for _ in range(20):
            Grade.objects.create(
                student_id=random.randint(1, 100),
                fan_id=random.randint(1, 10),
                baho=round(random.uniform(2.0, 5.0), 1),
                sana=fake.date_between(start_date="-1y", end_date="today"),
            )
        self.stdout.write(self.style.SUCCESS("20 ta Grade yaratildi"))