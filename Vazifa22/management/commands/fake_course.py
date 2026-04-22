import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Course

fake = Faker()

class Command(BaseCommand):
    help = "Course uchun fake data"

    def handle(self, *args, **kwargs):
        darajalar = ["Boshlang'ich", "O'rta", "Yuqori", "Professional"]
        for _ in range(10):
            Course.objects.create(
                nomi=fake.bs().capitalize(),
                narxi=round(random.uniform(200_000, 2_000_000), 2),
                davomiyligi=random.randint(30, 365),
                darajasi=random.choice(darajalar),
                chegirma_foizi=round(random.uniform(0, 30), 1),
            )
        self.stdout.write(self.style.SUCCESS("10 ta Course yaratildi"))