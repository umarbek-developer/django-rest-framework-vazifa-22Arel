import random
from django.core.management.base import BaseCommand
from Vazifa22.models import Table

class Command(BaseCommand):
    help = "Table uchun fake data"

    def handle(self, *args, **kwargs):
        for i in range(1, 16):
            Table.objects.create(
                raqami=i,
                orindiqlar_soni=random.choice([2, 4, 6, 8]),
                holati=random.choice(["band", "bosh"]),
                qavat=random.randint(1, 3),
            )
        self.stdout.write(self.style.SUCCESS("15 ta Table yaratildi"))