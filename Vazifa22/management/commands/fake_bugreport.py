import random
from django.core.management.base import BaseCommand
from faker import Faker
from Vazifa22.models import BugReport

fake = Faker()

class Command(BaseCommand):
    help = "BugReport uchun fake data"

    def handle(self, *args, **kwargs):
        darajalar = ["low", "medium", "high", "critical"]
        loyihalar = ["CRM tizimi", "Mobile App", "Admin Panel", "API Gateway", "E-commerce"]
        xatoliklar = ["Login sahifasi ishlamaydi", "Ma'lumotlar saqlanmayapti",
                      "Sahifa yuklanmayapti", "To'lov xatoligi", "Foydalanuvchi ro'yxatdan o'ta olmayapti"]
        for _ in range(15):
            BugReport.objects.create(
                loyiha_nomi=random.choice(loyihalar),
                xatolik_tavsifi=random.choice(xatoliklar),
                jiddiylik_darajasi=random.choice(darajalar),
                topilgan_sana=fake.date_between(start_date="-6m", end_date="today"),
            )
        self.stdout.write(self.style.SUCCESS("15 ta BugReport yaratildi"))