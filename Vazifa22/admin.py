from django.contrib import admin
from .models import (
    Group, Course, Subject, Grade, LibraryCard,
    Category, Product, Customer, Order, Supplier,
    Doctor, Patient, Appointment, Medicine,
    Car, Driver, Route,
    HotelRoom, Employee, Movie,
    Athlete, Gym, Competition, Coach,
    Motorcycle, SparePart, AutoService,
    Dish, Waiter, Table,
    Apartment, Building, Land,
    Project, BugReport, Laptop,
    Song, Book, Exhibition, Podcast,
)


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ("nomi", "yonalishi", "ochilgan_sana", "talabalar_soni")


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("nomi", "narxi", "davomiyligi", "darajasi", "chegirma_foizi")


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("nomi", "dars_soati", "laboratoriya_borligi")


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ("student_id", "fan_id", "baho", "sana")


@admin.register(LibraryCard)
class LibraryCardAdmin(admin.ModelAdmin):
    list_display = ("student_id", "berilgan_sana", "amal_qilish_muddati")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("nomi", "tavsifi", "rasm_url")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("nomi", "kodi", "narxi", "miqdori", "ishlab_chiqaruvchi", "chegirma_narxi")


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("ismi", "familyasi", "telefon", "manzili", "jami_xaridi")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("mijoz_id", "sana", "umumiy_summa", "tolov_turi")


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ("kompaniya_nomi", "masul_shaxs", "telefon", "yetkazish_muddati")


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("ismi", "familyasi", "mutaxassisligi", "xona_raqami", "tajribasi", "mutaxassis_darajasi")


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("ismi", "familyasi", "qon_guruhi", "yoshi")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("bemor_id", "shifokor_id", "sana", "vaqt", "shikoyati")


@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ("nomi", "dozasi", "turi", "muddati", "qollash_usuli")


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ("markasi", "modeli", "rangi", "davlat_raqami", "yili")


@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ("ismi", "familyasi", "guvohnoma_toifasi", "tajribasi", "reytingi", "bonus")


@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ("boshlangich_nuqta", "yakuniy_nuqta", "masofa", "davomiyligi")


@admin.register(HotelRoom)
class HotelRoomAdmin(admin.ModelAdmin):
    list_display = ("raqami", "qavat", "turi", "narxi", "band_holati")


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("ismi", "familyasi", "lavozimi", "kirgan_sanasi", "ish_haqi", "bonus_foizi")


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ("nomi", "janri", "rejissyor", "davomiyligi", "chiqish_yili")


@admin.register(Athlete)
class AthleteAdmin(admin.ModelAdmin):
    list_display = ("ismi", "familya", "sport_turi", "boyi", "vazni")


@admin.register(Gym)
class GymAdmin(admin.ModelAdmin):
    list_display = ("nomi", "manzili", "oylik_abonement_narxi", "ish_vaqti")


@admin.register(Competition)
class CompetitionAdmin(admin.ModelAdmin):
    list_display = ("nomi", "sana", "mukofot_jamgarmasi", "manzili")


@admin.register(Coach)
class CoachAdmin(admin.ModelAdmin):
    list_display = ("ismi", "familya", "tajribasi", "ixtisosligi", "oylik_maosh")


@admin.register(Motorcycle)
class MotorcycleAdmin(admin.ModelAdmin):
    list_display = ("markasi", "modeli", "kubaturasi", "rangi", "narxi")


@admin.register(SparePart)
class SparePartAdmin(admin.ModelAdmin):
    list_display = ("nomi", "qaysi_mashinaga", "zavod_kodi", "narxi", "kafolati")


@admin.register(AutoService)
class AutoServiceAdmin(admin.ModelAdmin):
    list_display = ("klient_ismi", "mashina_raqami", "muammo", "usta_ismi", "narxi")


@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ("nomi", "narxi", "kaloriyasi", "tayyorlanish_vaqti")


@admin.register(Waiter)
class WaiterAdmin(admin.ModelAdmin):
    list_display = ("ismi", "familya", "stol_raqamlari", "tajribasi", "reytingi")


@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ("raqami", "orindiqlar_soni", "holati", "qavat")


@admin.register(Apartment)
class ApartmentAdmin(admin.ModelAdmin):
    list_display = ("uy_raqami", "xonalar_soni", "maydoni", "qavat", "narxi")


@admin.register(Building)
class BuildingAdmin(admin.ModelAdmin):
    list_display = ("nomi", "qavatlar_soni", "qurilgan_yili", "manzili", "turi")


@admin.register(Land)
class LandAdmin(admin.ModelAdmin):
    list_display = ("kadastr_raqami", "maydoni", "turi", "manzili")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("nomi", "muddat", "byudjet", "masul_shaxs", "holati")


@admin.register(BugReport)
class BugReportAdmin(admin.ModelAdmin):
    list_display = ("loyiha_nomi", "xatolik_tavsifi", "jiddiylik_darajasi", "topilgan_sana")


@admin.register(Laptop)
class LaptopAdmin(admin.ModelAdmin):
    list_display = ("brend", "protsessor", "ram_hajmi", "xotira", "narxi")


@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    list_display = ("nomi", "ijrochi", "janri", "davomiyligi", "yili")


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("nomi", "muallif", "betlar_soni", "janri", "nashriyot")


@admin.register(Exhibition)
class ExhibitionAdmin(admin.ModelAdmin):
    list_display = ("nomi", "sana", "chipta_narxi", "mavzusi", "tashkilotchi")


@admin.register(Podcast)
class PodcastAdmin(admin.ModelAdmin):
    list_display = ("nomi", "mavzusi", "muallif", "qismlar_soni", "platforma")