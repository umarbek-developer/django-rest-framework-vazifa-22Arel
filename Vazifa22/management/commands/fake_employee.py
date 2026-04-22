import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Employee

fake = Faker()

class Command(BaseCommand):
    help = "Employee uchun fake data"

    def handle(self, *args, **kwargs):
        lavozimlar = ["Dasturchi", "Dizayner", "Menejer", "Hisobchi",
                      "Direktor", "Marketing mutaxassisi", "Sotuvchi", "HR"]
        for _ in range(12):
            Employee.objects.create(
                ismi=fake.first_name(),
                familyasi=fake.last_name(),
                lavozimi=random.choice(lavozimlar),
                kirgan_sanasi=fake.date_between(start_date="-5y", end_date="today"),
                ish_haqi=round(random.uniform(2_000_000, 15_000_000), 2),
                bonus_foizi=round(random.uniform(5, 25), 1),
            )
        self.stdout.write(self.style.SUCCESS("12 ta Employee yaratildi"))