from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import *
# Register your models here.

@admin.register(user)
class CustomUserAdmin(UserAdmin):

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations personnelles", {
            "fields": (
                "first_name",
                "last_name",
                "email",
            )
        }),
    )

@admin.register(doctor)
class doctorAdmin(admin.ModelAdmin):
    list_display = ("username","licence_number")
    search_fields = ("phone","licence_number")
    list_filter = ("username",)
    ordering = ("licence_number",)

    fieldsets = (
        ("Compte", {
            "fields": (
                "username",
                "first_name",
                "last_name",
                "email",
            )
        }),
        ("Médecin", {
            "fields": (
                "phone",
                "licence_number",
                "speciality",
            )
        }),
    )


@admin.register(patient)
class patientAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Compte", {
            "fields": (
                "username",
                "first_name",
                "last_name",
                "email",
            )
        }),
        ("Patient", {
            "fields": (
                "phone",
                "birth_date",
                "national_id",
            )
        }),
    )

@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    pass