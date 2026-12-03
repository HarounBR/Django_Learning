from django.contrib import admin
from .models import *

# Register your models here.
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("reason","appointment_date")
    search_fields = ("status","appointment_date")
    list_filter = ("reason",)
    ordering = ("appointment_date",)