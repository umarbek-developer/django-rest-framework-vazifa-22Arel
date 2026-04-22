import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import Patient

fake = Faker()

class Command(BaseCommand):
    help = "Patient uchun fake data"

    def handle(self, *args, **kwargs):
        qon_guruhlari = ["A(I)+", "A(I)-", "B(II)+", "B(II)-", "AB(IV)+", "O(I)+"]
        for _ in range(15):
            Patient.objects.create(
                ismi=fake.first_name(),
                familyasi=fake.last_name(),
                kasallik_tarixi=fake.sentence(nb_words=10),
                qon_guruhi=random.choice(qon_guruhlari),
                yoshi=random.randint(1, 90),
            )
        self.stdout.write(self.style.SUCCESS("15 ta Patient yaratildi"))