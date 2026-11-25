from django.contrib import admin
from .models import Empleados

# Register your models here.
@admin.register("Empleados")
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "email", "telefono")
    search_fields = ("nombre", "email")
    list_filter = ("nombre", "email")