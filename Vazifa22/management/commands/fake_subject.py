import random
from django.core.management.base import BaseCommand
from Vazifa22.models import Subject

class Command(BaseCommand):
    help = "Subject uchun fake data"

    def handle(self, *args, **kwargs):
        fanlar = ["Matematika", "Fizika", "Kimyo", "Biologiya", "Ingliz tili",
                  "Tarix", "Geografiya", "Informatika", "Adabiyot", "Chizmachilik"]
        for fan in fanlar:
            Subject.objects.create(
                nomi=fan,
                dars_soati=random.randint(30, 120),
                laboratoriya_borligi=random.choice([True, False]),
            )
        self.stdout.write(self.style.SUCCESS("10 ta Subject yaratildi"))