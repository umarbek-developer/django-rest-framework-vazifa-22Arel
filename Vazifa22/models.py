from django.db import models




class Group(models.Model):
    nomi = models.CharField(max_length=100)
    yonalishi = models.CharField(max_length=100)
    ochilgan_sana = models.DateField()
    talabalar_soni = models.PositiveIntegerField()

    def __str__(self):
        return self.nomi

    class Meta:
        verbose_name = "Guruh"
        verbose_name_plural = "Guruhlar"


class Course(models.Model):
    """
    Custom fields: chegirma_foizi
    Custom methods: get_chegirma_narxi(), is_qimmat()
    """
    nomi = models.CharField(max_length=100)
    narxi = models.DecimalField(max_digits=10, decimal_places=2)
    davomiyligi = models.PositiveIntegerField(help_text="Kunlarda")
    darajasi = models.CharField(max_length=50)
    chegirma_foizi = models.FloatField(default=0.0, help_text="Chegirma foizi (0-100)")

    def get_chegirma_narxi(self):
        """Chegirma qo'llanilgan narxni qaytaradi"""
        chegirma = self.narxi * (self.chegirma_foizi / 100)
        return round(float(self.narxi) - float(chegirma), 2)

    def is_qimmat(self):
        """Narxi 1,000,000 dan oshsa True qaytaradi"""
        return self.narxi > 1_000_000

    def __str__(self):
        return f"{self.nomi} ({self.darajasi})"

    class Meta:
        verbose_name = "Kurs"
        verbose_name_plural = "Kurslar"


class Subject(models.Model):
    nomi = models.CharField(max_length=100)
    dars_soati = models.PositiveIntegerField()
    laboratoriya_borligi = models.BooleanField(default=False)

    def __str__(self):
        return self.nomi

    class Meta:
        verbose_name = "Fan"
        verbose_name_plural = "Fanlar"


class Grade(models.Model):
    student_id = models.PositiveIntegerField()
    fan_id = models.PositiveIntegerField()
    baho = models.FloatField()
    sana = models.DateField()

    def __str__(self):
        return f"Student {self.student_id} - Baho: {self.baho}"

    class Meta:
        verbose_name = "Baho"
        verbose_name_plural = "Baholar"


class LibraryCard(models.Model):
    student_id = models.PositiveIntegerField()
    berilgan_sana = models.DateField()
    amal_qilish_muddati = models.DateField()

    def __str__(self):
        return f"Kutubxona kartasi - Student {self.student_id}"

    class Meta:
        verbose_name = "Kutubxona kartasi"
        verbose_name_plural = "Kutubxona kartalari"




class Category(models.Model):
    nomi = models.CharField(max_length=100)
    tavsifi = models.TextField(blank=True)
    rasm_url = models.URLField(blank=True)

    def __str__(self):
        return self.nomi

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"


class Product(models.Model):
    """
    Custom fields: chegirma_narxi
    Custom methods: get_umumiy_qiymat(), is_sotuvda()
    """
    nomi = models.CharField(max_length=150)
    kodi = models.CharField(max_length=50, unique=True)
    narxi = models.DecimalField(max_digits=12, decimal_places=2)
    miqdori = models.PositiveIntegerField()
    ishlab_chiqaruvchi = models.CharField(max_length=100)
    chegirma_narxi = models.DecimalField(
        max_digits=12, decimal_places=2, null=True, blank=True,
        help_text="Chegirma narxi (ixtiyoriy)"
    )

    def get_umumiy_qiymat(self):
        """Ombordagi tovarning umumiy qiymatini qaytaradi"""
        return float(self.narxi) * self.miqdori

    def is_sotuvda(self):
        """Miqdori 0 dan katta bo'lsa True qaytaradi"""
        return self.miqdori > 0

    def __str__(self):
        return f"{self.nomi} [{self.kodi}]"

    class Meta:
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"


class Customer(models.Model):
    ismi = models.CharField(max_length=100)
    familyasi = models.CharField(max_length=100)
    telefon = models.CharField(max_length=20)
    manzili = models.TextField()
    jami_xaridi = models.DecimalField(max_digits=14, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.ismi} {self.familyasi}"

    class Meta:
        verbose_name = "Mijoz"
        verbose_name_plural = "Mijozlar"


class Order(models.Model):
    TOLOV_TURLARI = [
        ('naqd', 'Naqd'),
        ('karta', 'Karta'),
        ('online', 'Online'),
    ]
    mijoz_id = models.PositiveIntegerField()
    sana = models.DateField()
    umumiy_summa = models.DecimalField(max_digits=14, decimal_places=2)
    tolov_turi = models.CharField(max_length=20, choices=TOLOV_TURLARI)

    def __str__(self):
        return f"Buyurtma #{self.pk} - {self.sana}"

    class Meta:
        verbose_name = "Buyurtma"
        verbose_name_plural = "Buyurtmalar"


class Supplier(models.Model):
    kompaniya_nomi = models.CharField(max_length=150)
    masul_shaxs = models.CharField(max_length=100)
    telefon = models.CharField(max_length=20)
    yetkazish_muddati = models.PositiveIntegerField(help_text="Kunlarda")

    def __str__(self):
        return self.kompaniya_nomi

    class Meta:
        verbose_name = "Ta'minotchi"
        verbose_name_plural = "Ta'minotchilar"




class Doctor(models.Model):
    """
    Custom fields: mutaxassis_darajasi
    Custom methods: get_full_name(), is_tajribali()
    """
    ismi = models.CharField(max_length=100)
    familyasi = models.CharField(max_length=100)
    mutaxassisligi = models.CharField(max_length=100)
    xona_raqami = models.CharField(max_length=10)
    tajribasi = models.PositiveIntegerField(help_text="Yillarda")
    mutaxassis_darajasi = models.CharField(
        max_length=50,
        choices=[('junior', 'Junior'), ('senior', 'Senior'), ('bosh', 'Bosh shifokor')],
        default='junior'
    )

    def get_full_name(self):
        """Shifokorning to'liq ismini qaytaradi"""
        return f"Dr. {self.ismi} {self.familyasi}"

    def is_tajribali(self):
        """10 yildan ko'p tajribasi bo'lsa True qaytaradi"""
        return self.tajribasi >= 10

    def __str__(self):
        return self.get_full_name()

    class Meta:
        verbose_name = "Shifokor"
        verbose_name_plural = "Shifokorlar"


class Patient(models.Model):
    ismi = models.CharField(max_length=100)
    familyasi = models.CharField(max_length=100)
    kasallik_tarixi = models.TextField(blank=True)
    qon_guruhi = models.CharField(max_length=5)
    yoshi = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.ismi} {self.familyasi}"

    class Meta:
        verbose_name = "Bemor"
        verbose_name_plural = "Bemorlar"


class Appointment(models.Model):
    bemor_id = models.PositiveIntegerField()
    shifokor_id = models.PositiveIntegerField()
    sana = models.DateField()
    vaqt = models.TimeField()
    shikoyati = models.TextField()

    def __str__(self):
        return f"Qabul: Bemor {self.bemor_id} - {self.sana}"

    class Meta:
        verbose_name = "Qabul"
        verbose_name_plural = "Qabullar"


class Medicine(models.Model):
    nomi = models.CharField(max_length=150)
    dozasi = models.CharField(max_length=50)
    turi = models.CharField(max_length=50)
    muddati = models.DateField()
    qollash_usuli = models.TextField()

    def __str__(self):
        return f"{self.nomi} ({self.dozasi})"

    class Meta:
        verbose_name = "Dori"
        verbose_name_plural = "Dorilar"



class Car(models.Model):
    markasi = models.CharField(max_length=100)
    modeli = models.CharField(max_length=100)
    rangi = models.CharField(max_length=50)
    davlat_raqami = models.CharField(max_length=20, unique=True)
    yili = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.markasi} {self.modeli} ({self.davlat_raqami})"

    class Meta:
        verbose_name = "Avtomobil"
        verbose_name_plural = "Avtomobillar"


class Driver(models.Model):
    """
    Custom fields: bonus
    Custom methods: get_full_name(), get_yulduzlar()
    """
    ismi = models.CharField(max_length=100)
    familyasi = models.CharField(max_length=100)
    guvohnoma_toifasi = models.CharField(max_length=5)
    tajribasi = models.PositiveIntegerField(help_text="Yillarda")
    reytingi = models.FloatField(help_text="1.0 - 5.0")
    bonus = models.DecimalField(
        max_digits=10, decimal_places=2, default=0,
        help_text="Oylik bonus miqdori"
    )

    def get_full_name(self):
        """Haydovchining to'liq ismini qaytaradi"""
        return f"{self.ismi} {self.familyasi}"

    def get_yulduzlar(self):
        """Reytingni yulduz ko'rinishida qaytaradi"""
        stars = round(self.reytingi)
        return "⭐" * stars

    def __str__(self):
        return self.get_full_name()

    class Meta:
        verbose_name = "Haydovchi"
        verbose_name_plural = "Haydovchilar"


class Route(models.Model):
    boshlangich_nuqta = models.CharField(max_length=150)
    yakuniy_nuqta = models.CharField(max_length=150)
    masofa = models.FloatField(help_text="Kilometrlarda")
    davomiyligi = models.PositiveIntegerField(help_text="Daqiqalarda")

    def __str__(self):
        return f"{self.boshlangich_nuqta} → {self.yakuniy_nuqta}"

    class Meta:
        verbose_name = "Marshrut"
        verbose_name_plural = "Marshrutlar"




class HotelRoom(models.Model):
    raqami = models.CharField(max_length=10)
    qavat = models.PositiveIntegerField()
    turi = models.CharField(max_length=50)
    narxi = models.DecimalField(max_digits=10, decimal_places=2)
    band_holati = models.BooleanField(default=False)

    def __str__(self):
        return f"Xona #{self.raqami} ({self.turi})"

    class Meta:
        verbose_name = "Mehmonxona xonasi"
        verbose_name_plural = "Mehmonxona xonalari"


class Employee(models.Model):
    """
    Custom fields: bonus_foizi
    Custom methods: get_full_name(), get_yillik_maosh(), get_oylik_bonus()
    """
    ismi = models.CharField(max_length=100)
    familyasi = models.CharField(max_length=100)
    lavozimi = models.CharField(max_length=100)
    kirgan_sanasi = models.DateField()
    ish_haqi = models.DecimalField(max_digits=12, decimal_places=2)
    bonus_foizi = models.FloatField(
        default=10.0,
        help_text="Oylik bonus foizi (masalan, 10 = 10%)"
    )

    def get_full_name(self):
        """Xodimning to'liq ismini qaytaradi"""
        return f"{self.ismi} {self.familyasi}"

    def get_yillik_maosh(self):
        """12 oylik umumiy maoshni qaytaradi"""
        return float(self.ish_haqi) * 12

    def get_oylik_bonus(self):
        """Oylik bonus miqdorini qaytaradi"""
        return round(float(self.ish_haqi) * (self.bonus_foizi / 100), 2)

    def __str__(self):
        return f"{self.get_full_name()} - {self.lavozimi}"

    class Meta:
        verbose_name = "Xodim"
        verbose_name_plural = "Xodimlar"


class Movie(models.Model):
    nomi = models.CharField(max_length=150)
    janri = models.CharField(max_length=50)
    rejissyor = models.CharField(max_length=100)
    davomiyligi = models.PositiveIntegerField(help_text="Daqiqalarda")
    chiqish_yili = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.nomi} ({self.chiqish_yili})"

    class Meta:
        verbose_name = "Film"
        verbose_name_plural = "Filmlar"




class Athlete(models.Model):
    ismi = models.CharField(max_length=100)
    familya = models.CharField(max_length=100)
    sport_turi = models.CharField(max_length=100)
    boyi = models.FloatField(help_text="Santimetrlarda")
    vazni = models.FloatField(help_text="Kilogrammda")

    def __str__(self):
        return f"{self.ismi} {self.familya} ({self.sport_turi})"

    class Meta:
        verbose_name = "Sportchi"
        verbose_name_plural = "Sportchilar"


class Gym(models.Model):
    nomi = models.CharField(max_length=150)
    manzili = models.TextField()
    oylik_abonement_narxi = models.DecimalField(max_digits=10, decimal_places=2)
    ish_vaqti = models.CharField(max_length=50)

    def __str__(self):
        return self.nomi

    class Meta:
        verbose_name = "Sport zali"
        verbose_name_plural = "Sport zallari"


class Competition(models.Model):
    nomi = models.CharField(max_length=150)
    sana = models.DateField()
    mukofot_jamgarmasi = models.DecimalField(max_digits=14, decimal_places=2)
    manzili = models.TextField()

    def __str__(self):
        return f"{self.nomi} ({self.sana})"

    class Meta:
        verbose_name = "Musobaqa"
        verbose_name_plural = "Musobaqalar"


class Coach(models.Model):
    ismi = models.CharField(max_length=100)
    familya = models.CharField(max_length=100)
    tajribasi = models.PositiveIntegerField()
    ixtisosligi = models.CharField(max_length=100)
    oylik_maosh = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.ismi} {self.familya} - {self.ixtisosligi}"

    class Meta:
        verbose_name = "Murabbiy"
        verbose_name_plural = "Murabbiylar"




class Motorcycle(models.Model):
    markasi = models.CharField(max_length=100)
    modeli = models.CharField(max_length=100)
    kubaturasi = models.PositiveIntegerField(help_text="cc")
    rangi = models.CharField(max_length=50)
    narxi = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.markasi} {self.modeli}"

    class Meta:
        verbose_name = "Mototsikl"
        verbose_name_plural = "Mototsikllar"


class SparePart(models.Model):
    nomi = models.CharField(max_length=150)
    qaysi_mashinaga = models.CharField(max_length=100)
    zavod_kodi = models.CharField(max_length=50)
    narxi = models.DecimalField(max_digits=10, decimal_places=2)
    kafolati = models.PositiveIntegerField(help_text="Oylarda")

    def __str__(self):
        return f"{self.nomi} ({self.qaysi_mashinaga})"

    class Meta:
        verbose_name = "Ehtiyot qism"
        verbose_name_plural = "Ehtiyot qismlar"


class AutoService(models.Model):
    klient_ismi = models.CharField(max_length=150)
    mashina_raqami = models.CharField(max_length=20)
    muammo = models.TextField()
    usta_ismi = models.CharField(max_length=100)
    narxi = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.klient_ismi} - {self.mashina_raqami}"

    class Meta:
        verbose_name = "Avtoservis"
        verbose_name_plural = "Avtoservislar"




class Dish(models.Model):
    nomi = models.CharField(max_length=150)
    tarkibi = models.TextField()
    narxi = models.DecimalField(max_digits=10, decimal_places=2)
    kaloriyasi = models.PositiveIntegerField()
    tayyorlanish_vaqti = models.PositiveIntegerField(help_text="Daqiqalarda")

    def __str__(self):
        return self.nomi

    class Meta:
        verbose_name = "Taom"
        verbose_name_plural = "Taomlar"


class Waiter(models.Model):
    ismi = models.CharField(max_length=100)
    familya = models.CharField(max_length=100)
    stol_raqamlari = models.CharField(max_length=100)
    tajribasi = models.PositiveIntegerField()
    reytingi = models.FloatField()

    def __str__(self):
        return f"{self.ismi} {self.familya}"

    class Meta:
        verbose_name = "Ofitsiant"
        verbose_name_plural = "Ofitsiantlar"


class Table(models.Model):
    HOLAT_CHOICES = [('band', 'Band'), ('bosh', 'Bosh')]
    raqami = models.PositiveIntegerField(unique=True)
    orindiqlar_soni = models.PositiveIntegerField()
    holati = models.CharField(max_length=10, choices=HOLAT_CHOICES, default='bosh')
    qavat = models.PositiveIntegerField()

    def __str__(self):
        return f"Stol #{self.raqami} ({self.holati})"

    class Meta:
        verbose_name = "Stol"
        verbose_name_plural = "Stollar"



class Apartment(models.Model):
    uy_raqami = models.CharField(max_length=20)
    xonalar_soni = models.PositiveIntegerField()
    maydoni = models.FloatField(help_text="Kv.m")
    qavat = models.PositiveIntegerField()
    narxi = models.DecimalField(max_digits=14, decimal_places=2)

    def __str__(self):
        return f"Kvartira #{self.uy_raqami} ({self.xonalar_soni} xona)"

    class Meta:
        verbose_name = "Kvartira"
        verbose_name_plural = "Kvartiralari"


class Building(models.Model):
    nomi = models.CharField(max_length=150)
    qavatlar_soni = models.PositiveIntegerField()
    qurilgan_yili = models.PositiveIntegerField()
    manzili = models.TextField()
    turi = models.CharField(max_length=50)

    def __str__(self):
        return self.nomi

    class Meta:
        verbose_name = "Bino"
        verbose_name_plural = "Binolar"


class Land(models.Model):
    TUR_CHOICES = [
        ('qishloq_xojaligi', "Qishloq xo'jaligi"),
        ('turar_joy', 'Turar joy'),
    ]
    maydoni = models.FloatField(help_text="Sotixda")
    turi = models.CharField(max_length=30, choices=TUR_CHOICES)
    manzili = models.TextField()
    kadastr_raqami = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return f"{self.kadastr_raqami} ({self.turi})"

    class Meta:
        verbose_name = "Yer uchastkasi"
        verbose_name_plural = "Yer uchastkalari"



class Project(models.Model):
    HOLAT_CHOICES = [
        ('rejalashtirilgan', 'Rejalashtirilgan'),
        ('jarayonda', 'Jarayonda'),
        ('yakunlangan', 'Yakunlangan'),
    ]
    nomi = models.CharField(max_length=150)
    muddat = models.DateField()
    byudjet = models.DecimalField(max_digits=14, decimal_places=2)
    masul_shaxs = models.CharField(max_length=100)
    holati = models.CharField(max_length=30, choices=HOLAT_CHOICES, default='rejalashtirilgan')

    def __str__(self):
        return f"{self.nomi} [{self.holati}]"

    class Meta:
        verbose_name = "Loyiha"
        verbose_name_plural = "Loyihalar"


class BugReport(models.Model):
    loyiha_nomi = models.CharField(max_length=150)
    xatolik_tavsifi = models.TextField()
    jiddiylik_darajasi = models.CharField(
        max_length=20,
        choices=[('low', 'Past'), ('medium', "O'rta"), ('high', 'Yuqori'), ('critical', 'Kritik')]
    )
    topilgan_sana = models.DateField()

    def __str__(self):
        return f"Bug: {self.loyiha_nomi} [{self.jiddiylik_darajasi}]"

    class Meta:
        verbose_name = "Xatolik hisoboti"
        verbose_name_plural = "Xatolik hisobotlari"


class Laptop(models.Model):
    brend = models.CharField(max_length=100)
    protsessor = models.CharField(max_length=100)
    ram_hajmi = models.PositiveIntegerField(help_text="GB")
    xotira = models.PositiveIntegerField(help_text="GB")
    narxi = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.brend} ({self.protsessor}, {self.ram_hajmi}GB RAM)"

    class Meta:
        verbose_name = "Noutbuk"
        verbose_name_plural = "Noutbuklar"



class Song(models.Model):
    nomi = models.CharField(max_length=150)
    ijrochi = models.CharField(max_length=100)
    janri = models.CharField(max_length=50)
    davomiyligi = models.PositiveIntegerField(help_text="Sekundlarda")
    yili = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.nomi} - {self.ijrochi}"

    class Meta:
        verbose_name = "Qo'shiq"
        verbose_name_plural = "Qo'shiqlar"


class Book(models.Model):
    nomi = models.CharField(max_length=200)
    muallif = models.CharField(max_length=100)
    betlar_soni = models.PositiveIntegerField()
    janri = models.CharField(max_length=50)
    nashriyot = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nomi} ({self.muallif})"

    class Meta:
        verbose_name = "Kitob"
        verbose_name_plural = "Kitoblar"


class Exhibition(models.Model):
    nomi = models.CharField(max_length=150)
    sana = models.DateField()
    chipta_narxi = models.DecimalField(max_digits=10, decimal_places=2)
    mavzusi = models.CharField(max_length=150)
    tashkilotchi = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nomi} ({self.sana})"

    class Meta:
        verbose_name = "Ko'rgazma"
        verbose_name_plural = "Ko'rgazmalar"


class Podcast(models.Model):
    nomi = models.CharField(max_length=150)
    mavzusi = models.CharField(max_length=150)
    muallif = models.CharField(max_length=100)
    qismlar_soni = models.PositiveIntegerField()
    platforma = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nomi} by {self.muallif}"

    class Meta:
        verbose_name = "Podcast"
        verbose_name_plural = "Podcastlar"