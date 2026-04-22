import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Appointment

fake = Faker()

class Command(BaseCommand):
    help = "Appointment uchun fake data"

    def handle(self, *args, **kwargs):
        for _ in range(15):
            Appointment.objects.create(
                bemor_id=random.randint(1, 15),
                shifokor_id=random.randint(1, 10),
                sana=fake.date_between(start_date="-3m", end_date="+1m"),
                vaqt=fake.time_object(),
                shikoyati=fake.sentence(nb_words=8),
            )
        self.stdout.write(self.style.SUCCESS("15 ta Appointment yaratildi"))